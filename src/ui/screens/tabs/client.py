from __future__ import annotations

from textual.app import ComposeResult
from textual.containers import Grid, Horizontal, Vertical, VerticalScroll
from textual.widgets import Button, Checkbox, Input, Static, TabPane


CLIENT_CSS = """
#client-tools {
    width: 1fr;
    height: 1fr;
    padding: 1 2 2 2;
}


/* =========================================================================
 * Shared cards
 * ====================================================================== */

.client-tool-card {
    width: 1fr;
    height: auto;

    padding: 1 2;

    border: round $surface-lighten-2;
}

.client-tool-card:hover {
    border: round $primary;
}

.client-card-header {
    width: 1fr;
    height: auto;
    margin-bottom: 1;
}

.client-card-heading {
    width: 1fr;
    height: auto;
}

.client-card-kicker {
    width: auto;
    height: 1;

    color: $text-muted;
    text-style: bold;
}

.client-card-title {
    width: auto;
    height: 1;
    margin-top: 1;

    color: $foreground;
    text-style: bold;
}

.client-card-description {
    width: 1fr;
    height: auto;
    min-height: 2;
    margin-top: 1;

    color: $text-muted;
}

.client-card-toggle {
    width: auto;
    height: auto;
    margin-left: 2;
}


/* =========================================================================
 * Shared status/footer row
 * ====================================================================== */

.client-card-footer {
    width: 1fr;
    height: 3;

    padding-top: 1;

    border-top: solid $surface-lighten-2;
}

.client-card-state {
    width: 1fr;
    height: 1;

    color: $text-muted;
}

.client-card-state-value {
    width: auto;
    height: 1;

    color: $foreground;
    text-style: bold;
}


/* =========================================================================
 * Top row
 * ====================================================================== */

#client-top-row {
    width: 1fr;
    height: 19;

    grid-size: 2;
    grid-columns: 1fr 2fr;
    grid-rows: 1fr;
    grid-gutter: 2;

    margin-bottom: 1;
}

#client-top-row > .client-tool-card {
    height: 19;
}


/* =========================================================================
 * Autoaccept
 * ====================================================================== */

#client-autoaccept-card {
    height: 19;
}

#client-autoaccept-details {
    width: 1fr;
    height: 1fr;

    margin-top: 1;
    padding-top: 1;

    border-top: solid $surface-lighten-2;
}

.client-autoaccept-section-title {
    width: 1fr;
    height: 1;

    margin-bottom: 1;

    color: $text-muted;
    text-style: bold;
}

.client-autoaccept-row {
    width: 1fr;
    height: 2;
}

.client-autoaccept-label {
    width: 1fr;
    height: 1;

    color: $text-muted;
}

.client-autoaccept-value {
    width: auto;
    height: 1;

    color: $foreground;
    text-style: bold;
}


/* =========================================================================
 * Lobby
 * ====================================================================== */

.client-lobby-card {
    height: 19;
}

#client-lobby-status {
    width: auto;
    height: 1;

    margin-left: 2;
    padding: 0 1;

    color: $text-muted;
    text-style: bold;
}

#client-lobby-roster {
    width: 1fr;
    height: 4;

    margin-top: 1;
    padding: 1 2;

    color: $text-muted;

    border: round $surface-lighten-1;

    content-align: center middle;
    text-align: center;
}

#client-lobby-actions {
    width: 1fr;
    height: 3;

    margin-top: 1;
}

#client-lobby-actions Button {
    width: auto;
    min-width: 16;

    margin-right: 1;
}

.client-action-spacer {
    width: 1fr;
    height: 1;
}

#client-lobby-dodge {
    min-width: 12;
    margin-right: 0;
}


/* =========================================================================
 * Secondary row
 * ====================================================================== */

#client-secondary-row {
    width: 1fr;
    height: 15;

    grid-size: 3;
    grid-columns: 1fr 1fr 1fr;
    grid-rows: 1fr;
    grid-gutter: 2;

    margin-bottom: 1;
}

#client-secondary-row > .client-tool-card {
    height: 15;
}

.client-secondary-content {
    width: 1fr;
    height: 1fr;
}

.client-secondary-action {
    width: 1fr;
    height: 3;
}


/* =========================================================================
 * Profile icon
 * ====================================================================== */

.client-input-row {
    width: 1fr;
    height: 3;
}

.client-input-row Input {
    width: 1fr;
    height: 3;

    margin-right: 1;
}

.client-input-row Button {
    width: 10;
    height: 3;
}


/* =========================================================================
 * Challenge tokens
 * ====================================================================== */

.client-wide-action {
    width: 1fr;
    height: 3;
}


/* =========================================================================
 * API action
 * ====================================================================== */

#client-api-card {
    width: 1fr;
    height: 9;

    padding: 1 2;

    border: round $surface-lighten-2;
}

#client-api-card:hover {
    border: round $primary;
}

#client-api-copy {
    width: 1fr;
    height: 1fr;
}

#client-api-action {
    width: 35;
    height: 1fr;

    align: center middle;
}

#open-posting-here {
    width: 35;
    height: 3;
}


/* =========================================================================
 * Footer
 * ====================================================================== */

#client-tools-placeholder-note {
    width: 1fr;
    height: auto;

    margin-top: 1;
    padding: 0 1;

    color: $text-muted;
    text-style: italic;

    text-align: center;
}
"""


def compose_client_tab() -> ComposeResult:
    with TabPane("Client", id="lcu"):
        with VerticalScroll(id="client-tools"):

            # =================================================================
            # Autoaccept + Lobby
            # =================================================================

            with Grid(id="client-top-row"):

                # -------------------------------------------------------------
                # Autoaccept
                # -------------------------------------------------------------

                with Vertical(
                    id="client-autoaccept-card",
                    classes="client-tool-card",
                ):
                    with Horizontal(classes="client-card-header"):
                        with Vertical(classes="client-card-heading"):
                            yield Static(
                                "MATCHMAKING",
                                classes="client-card-kicker",
                            )
                            yield Static(
                                "Autoaccept",
                                classes="client-card-title",
                            )

                        yield Checkbox(
                            "Enabled",
                            id="client-autoaccept",
                            classes="client-card-toggle",
                            compact=True,
                        )

                    yield Static(
                        "Automatically accept the ready check when "
                        "a match is found",
                        classes="client-card-description",
                    )

                    with Vertical(id="client-autoaccept-details"):
                        yield Static(
                            "BEHAVIOR",
                            classes="client-autoaccept-section-title",
                        )

                        with Horizontal(classes="client-autoaccept-row"):
                            yield Static(
                                "Trigger",
                                classes="client-autoaccept-label",
                            )
                            yield Static(
                                "Ready check",
                                classes="client-autoaccept-value",
                            )

                    with Horizontal(classes="client-autoaccept-row"):
                        yield Static(
                            "Status",
                            classes="client-card-state",
                        )
                        yield Static(
                            "Disconnected",
                            id="client-autoaccept-mode",
                            classes="client-card-state-value",
                        )

                # -------------------------------------------------------------
                # Lobby Reveal
                # -------------------------------------------------------------

                with Vertical(
                    classes="client-tool-card client-lobby-card",
                ):
                    with Horizontal(classes="client-card-header"):
                        with Vertical(classes="client-card-heading"):
                            yield Static(
                                "CURRENT LOBBY · WORK IN PROGRESS",
                                classes="client-card-kicker",
                            )
                            yield Static(
                                "Lobby Reveal (team-only)",
                                classes="client-card-title",
                            )

                        yield Static(
                            "NO LOBBY",
                            id="client-lobby-status",
                        )

                    yield Static(
                        "Inspect the players in your current lobby",
                        classes="client-card-description",
                    )

                    yield Static(
                        "No active lobby\n"
                        "Player information will appear here when detected",
                        id="client-lobby-roster",
                    )

                    with Horizontal(id="client-lobby-actions"):
                        yield Button(
                            "Reveal players",
                            id="client-lobby-reveal",
                            disabled=True,
                        )

                        yield Button(
                            "Open all on OP.GG",
                            id="client-lobby-opgg",
                            disabled=True,
                        )

                        yield Static(
                            "",
                            classes="client-action-spacer",
                        )

                        yield Button(
                            "Dodge",
                            id="client-lobby-dodge",
                            variant="error",
                            disabled=True,
                        )

            # =================================================================
            # Presence + Profile + Identity
            # =================================================================

            with Grid(id="client-secondary-row"):

                # -------------------------------------------------------------
                # Appear offline
                # -------------------------------------------------------------

                with Vertical(classes="client-tool-card"):
                    with Vertical(classes="client-secondary-content"):
                        with Horizontal(classes="client-card-header"):
                            with Vertical(classes="client-card-heading"):
                                yield Static(
                                    "PRESENCE",
                                    classes="client-card-kicker",
                                )
                                yield Static(
                                    "Appear offline",
                                    classes="client-card-title",
                                )

                            yield Checkbox(
                                "Work in progress",
                                id="client-appear-offline",
                                classes="client-card-toggle",
                                compact=True,
                                disabled=True,
                            )

                        yield Static(
                            "Hide your online presence from the friends list\n" \
                            "Warning: you lose access to chat",
                            classes="client-card-description",
                        )

                    with Horizontal(
                        classes=(
                            "client-card-footer "
                            "client-secondary-action"
                        ),
                    ):
                        yield Static(
                            "Visibility",
                            classes="client-card-state",
                        )
                        yield Static(
                            "Online",
                            id="client-presence-state",
                            classes="client-card-state-value",
                        )

                # -------------------------------------------------------------
                # Profile icon
                # -------------------------------------------------------------

                with Vertical(classes="client-tool-card"):
                    with Vertical(classes="client-secondary-content"):
                        yield Static(
                            "PROFILE",
                            classes="client-card-kicker",
                        )
                        yield Static(
                            "Profile icon",
                            classes="client-card-title",
                        )
                        yield Static(
                            "Set your profile icon by ID",
                            classes="client-card-description",
                        )

                    with Horizontal(
                        classes=(
                            "client-input-row "
                            "client-secondary-action"
                        ),
                    ):
                        yield Input(
                            placeholder="Icon ID",
                            type="integer",
                            id="client-icon-id",
                        )

                        yield Button(
                            "Set",
                            id="client-icon-apply",
                        )

                # -------------------------------------------------------------
                # Challenge tokens
                # -------------------------------------------------------------

                with Vertical(classes="client-tool-card"):
                    with Vertical(classes="client-secondary-content"):
                        yield Static(
                            "IDENTITY",
                            classes="client-card-kicker",
                        )
                        yield Static(
                            "Challenge tokens",
                            classes="client-card-title",
                        )
                        yield Static(
                            "Clear the challenge tokens displayed "
                            "on your profile",
                            classes="client-card-description",
                        )

                    yield Button(
                        "Remove challenge tokens",
                        id="client-remove-challenge-tokens",
                        classes=(
                            "client-wide-action "
                            "client-secondary-action"
                        ),
                    )

            # =================================================================
            # API client
            # =================================================================

            with Horizontal(id="client-api-card"):
                with Vertical(id="client-api-copy"):
                    yield Static(
                        "DEVELOPER",
                        classes="client-card-kicker",
                    )
                    yield Static(
                        "LCU API Interface",
                        classes="client-card-title",
                    )
                    yield Static(
                        "Interact with the League Client API directly",
                        classes="client-card-description",
                    )

                with Vertical(id="client-api-action"):
                    yield Button(
                        "Open LCU Interface",
                        id="open-posting-here",
                        variant="primary",
                    )
