#!/usr/bin/env python3
from textual.app import App, ComposeResult
from textual.widgets import Label


class HolaMundoApp(App):
    def compose(self) -> ComposeResult:
        yield Label("Hola mundo")


if __name__ == "__main__":
    app = HolaMundoApp()
    app.run()
