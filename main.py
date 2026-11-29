import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path

def configure_logging() -> None:
    log_dir = Path(__file__).resolve().parent / "var" / "logs"
    log_dir.mkdir(parents=True, exist_ok=True)
    handler = RotatingFileHandler(
        log_dir / "hexvault.log",
        maxBytes=2_000_000,
        backupCount=3,
        encoding="utf-8",
    )
    handler.setFormatter(logging.Formatter(
        "%(asctime)s %(levelname)s %(name)s: %(message)s"
    ))
    logging.basicConfig(level=logging.INFO, handlers=[handler])


if __name__ == "__main__":
    configure_logging()
    from src.ui.screens.main_screen import Hexvault

    Hexvault().run()
