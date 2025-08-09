from mainGame import Boton,InicioVentana, ControlSonido
ANCHO  = 1000
ALTO = 600

import arcade

class Pausar(arcade.View):
    def __init__(self, fondo_pausa_image, nivel_class):
        super().__init__()

        self.fondo_pausa = None
        self.boton_salir = None
        self.boton_play = None
        self.boton_menu = None
        self.boton_rNiveles = None
        self.boton_reinicioJuego = None
        self.fondo_pausa_image = fondo_pausa_image
        self.nivel_class = nivel_class

    def on_show(self):
        self.fondo_pausa = arcade.load_texture(self.fondo_pausa_image)
        # Botones
        self.boton_salir = Boton("Recursos/Botones/Salir.png", ANCHO/2+450, ALTO/2+250, 80, 80)
        self.boton_play = Boton("Recursos/Botones/PlayGame.png", ANCHO/2, ALTO/2 - 20, 100, 100)
        self.boton_menu = Boton("Recursos/Botones/Menu.png", ANCHO/2, ALTO/2-120, 60, 60)
        self.boton_rNiveles = Boton("Recursos/Botones/Niveles.png", ANCHO/2+250, ALTO/2-90, 80, 80)
        self.boton_reinicioJuego = Boton("Recursos/Botones/Reinicio.png", ANCHO/2-280, ALTO/2-90, 80, 80)

    def on_draw(self):
        arcade.start_render()
        # FONDO
        arcade.draw_texture_rectangle(ANCHO // 2, ALTO // 2, ANCHO, ALTO, self.fondo_pausa)
        # Botones
        self.boton_salir.draw()
        self.boton_play.draw()
        self.boton_menu.draw()
        self.boton_rNiveles.draw()
        self.boton_reinicioJuego.draw()

    def on_mouse_press(self, x, y, button, modifiers):
        if self.boton_play.esta_pulsado(x, y):
            nivel_view = self.nivel_class()
            self.window.show_view(nivel_view)
        elif self.boton_menu.esta_pulsado(x, y):
            menu_view = InicioVentana()
            self.window.show_view(menu_view)
        elif self.boton_rNiveles.esta_pulsado(x, y):
            from Niveles.mainNiveles import NivelesVentana
            menuNiveles_view = NivelesVentana()
            self.window.show_view(menuNiveles_view)
        elif self.boton_reinicioJuego.esta_pulsado(x, y):
            nivel_view = self.nivel_class()
            self.window.show_view(nivel_view)
        elif self.boton_salir.esta_pulsado(x, y):
            arcade.close_window()
