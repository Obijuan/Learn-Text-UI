#!/usr/bin/env python3

# -- Evento mount: Este evento se genera cuando se entra en el modo
# -- aplicacion
from textual.app import App


class EventApp(App):

    # -- Funcion de retrollamada: Se ejecuta al arrancar la
    # -- aplicación
    def on_mount(self) -> None:

        # -- Cambiar el color del fondo
        self.screen.styles.background = "darkblue"


if __name__ == "__main__":
    app = EventApp()
    app.run()
