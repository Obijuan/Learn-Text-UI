#!/usr/bin/env python3
from textual.app import App, ComposeResult
from textual.widgets import Static, Button


class Led(Static):

    def set_state(self, state: bool):
        """Establecer el estado del LED"""

        # -- Obtener el caracter a mostrar en funcion del estado
        car = "O" if state else "*"

        # -- Actualizar la visualización del widget
        self.update(car)

    def on_mount(self):
        """Dibujar el LED inicial"""

        # -- LED apagado, inicialmente
        self.set_state(False)


class MyApp(App):

    # -- Crear el led
    led = Led()

    # -- Renderizado
    def compose(self) -> ComposeResult:

        # -- Dibujar el LED
        yield self.led

        # -- Dibujar pulsador ON
        yield Button("ON", id="btn_on")

    # -- Retrollamada del boton
    def on_button_pressed(self, event: Button.Pressed) -> None:

        # -- Solo hay un boton: Activar el led!
        self.led.set_state(True)


if __name__ == "__main__":
    app = MyApp()
    app.run()
