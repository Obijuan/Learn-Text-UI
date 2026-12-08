#!/usr/bin/env python3

from textual.app import App, ComposeResult
from textual.widgets import Button


class MyApp(App):
    def compose(self) -> ComposeResult:
        yield Button("Salir", id="btn-salir")

    # -- Funcion de retrollamada del pulsador
    def on_button_pressed(self, event: Button.Pressed) -> None:

        # -- Comprobar el boton de salir. Si pulsado, se termina
        if event.button.id == "btn-salir":
            self.exit()


if __name__ == "__main__":
    app = MyApp()
    app.run()
