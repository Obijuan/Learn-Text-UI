#!/usr/bin/env python3
from textual.app import App, ComposeResult
from textual.widgets import Static

# ------ LED encendido


# -- Widget: Un LED siempre encendido
class Led(Static):

    # -- Este método se ejecuta al comienzo
    def on_mount(self):

        # -- Actualizar la visualizacion
        self.update("O")


class MyApp(App):
    def compose(self) -> ComposeResult:
        yield Led()


if __name__ == "__main__":
    app = MyApp()
    app.run()
