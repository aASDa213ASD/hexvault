from __future__ import annotations

import threading
import time
from typing import Any

from src.lcu.client import (
    accept_ready_check,
    get_gameflow_phase,
    get_matchmaking_search_state,
)


class AutoAcceptService:
    IDLE_POLL_INTERVAL = 5.0
    ACTIVE_POLL_INTERVAL = 1.0
    ERROR_POLL_INTERVAL = 5.0

    STOP_TIMEOUT = 3.0
    MAX_ACCEPT_ATTEMPTS = 2

    def __init__(self) -> None:
        self._lock = threading.Lock()

        self._stop_event: threading.Event | None = None
        self._thread: threading.Thread | None = None

        self._running = False
        self._last_state: str | None = None
        self._last_phase: str | None = None
        self._last_error: str | None = None

        self._accepted_count = 0
        self._last_accept_at: float | None = None

    def start(self) -> bool:
        with self._lock:
            if self._thread is not None and self._thread.is_alive():
                return False

            stop_event = threading.Event()
            thread = threading.Thread(
                target=self._run,
                args=(stop_event,),
                name="auto-accept",
                daemon=True,
            )

            self._stop_event = stop_event
            self._thread = thread
            self._running = True
            self._last_error = None

            thread.start()

        return True

    def stop(self) -> bool:
        with self._lock:
            thread = self._thread
            stop_event = self._stop_event

            if thread is None:
                return False

            if stop_event is not None:
                stop_event.set()

        if thread is threading.current_thread():
            return True

        if thread.is_alive():
            thread.join(timeout=self.STOP_TIMEOUT)

        with self._lock:
            if thread.is_alive():
                return False

            if self._thread is thread:
                self._thread = None
                self._stop_event = None
                self._running = False

        return True

    def status(self) -> dict[str, Any]:
        with self._lock:
            return {
                "running": self._running,
                "last_state": self._last_state,
                "last_phase": self._last_phase,
                "last_error": self._last_error,
                "accepted_count": self._accepted_count,
                "last_accept_at": self._last_accept_at,
            }

    def _set_state(self, **values: object) -> None:
        with self._lock:
            for key, value in values.items():
                setattr(self, f"_{key}", value)

    def _record_accept(self) -> None:
        with self._lock:
            self._accepted_count += 1
            self._last_accept_at = time.time()
            self._last_error = None

    def _run(self, stop_event: threading.Event) -> None:
        handled_ready_check = False
        accept_attempts = 0

        try:
            while not stop_event.is_set():
                poll_interval = self.ACTIVE_POLL_INTERVAL

                try:
                    phase = get_gameflow_phase()
                    self._set_state(last_phase=phase)

                    if stop_event.is_set():
                        break

                    if phase is None:
                        self._set_state(last_state=None)
                        poll_interval = self.ERROR_POLL_INTERVAL

                    elif phase == "ReadyCheck":
                        self._set_state(last_state=None)

                        if not handled_ready_check:
                            accept_attempts += 1

                            try:
                                result = accept_ready_check()

                            except Exception as exc:  # noqa: BLE001
                                if (
                                    accept_attempts
                                    >= self.MAX_ACCEPT_ATTEMPTS
                                ):
                                    handled_ready_check = True

                                self._set_state(
                                    last_error=(
                                        f"Accept attempt "
                                        f"{accept_attempts} failed: {exc}"
                                    )
                                )

                            else:
                                if result and result.get("ok"):
                                    handled_ready_check = True
                                    self._record_accept()

                                elif (
                                    accept_attempts
                                    >= self.MAX_ACCEPT_ATTEMPTS
                                ):
                                    handled_ready_check = True

                                    status = (
                                        result.get("status")
                                        if result
                                        else None
                                    )

                                    self._set_state(
                                        last_error=(
                                            "Accept failed after "
                                            f"{accept_attempts} attempts "
                                            f"(status {status})"
                                        )
                                    )

                                else:
                                    status = (
                                        result.get("status")
                                        if result
                                        else None
                                    )

                                    self._set_state(
                                        last_error=(
                                            "Accept failed "
                                            f"(status {status}); retrying"
                                        )
                                    )

                    else:
                        handled_ready_check = False
                        accept_attempts = 0
                        self._set_state(last_error=None)

                        if phase == "Lobby":
                            state = get_matchmaking_search_state()
                            self._set_state(last_state=state)

                            if state == "Invalid":
                                poll_interval = self.IDLE_POLL_INTERVAL
                            elif state is None:
                                poll_interval = self.ERROR_POLL_INTERVAL
                            else:
                                poll_interval = self.ACTIVE_POLL_INTERVAL
                        else:
                            self._set_state(last_state=None)
                            poll_interval = self.ACTIVE_POLL_INTERVAL

                except Exception as exc:
                    self._set_state(last_error=str(exc))
                    poll_interval = self.ERROR_POLL_INTERVAL

                stop_event.wait(poll_interval)
        finally:
            with self._lock:
                if self._stop_event is stop_event:
                    self._running = False
                    self._thread = None
                    self._stop_event = None


auto_accept_service = AutoAcceptService()
