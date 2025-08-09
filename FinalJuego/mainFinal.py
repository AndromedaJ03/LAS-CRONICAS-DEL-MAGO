import arcade
from mainGame import Boton
from mainGame import InicioVentana

ANCHO = 1000
ALTO = 600


class FinalBase(arcade.View):
    def __init__(self, final_path, estrellas_obtenidas):
        super().__init__()
        self.final_textura = arcade.load_texture(final_path)
        self.boton_salir = Boton("Recursos/Botones/Salir.png", ANCHO/2+450, ALTO/2+250, 80, 80)
        self.boton_menu = Boton("Recursos/Botones/Menu.png", ANCHO/2-150, ALTO/2-150, 60, 60)
        self.boton_rNiveles = Boton("Recursos/Botones/Niveles.png", ANCHO/2+150, ALTO/2-150, 80, 80)
        self.boton_reinicioJuego = Boton("Recursos/Botones/Reinicio.png", ANCHO/2, ALTO/2-150, 80, 80)

        self.estrellas_obtenidas = estrellas_obtenidas  # Número de estrellas obtenidas en el nivel


    def dibujar_Final(self):
        arcade.start_render()
        arcade.draw_texture_rectangle(ANCHO // 2, ALTO // 2, ANCHO, ALTO, self.final_textura)
        self.boton_salir.draw()
        self.boton_menu.draw()
        self.boton_rNiveles.draw()
        self.boton_reinicioJuego.draw()

    
    def dibujar_estrellas(self):
        x = ANCHO / 2
        y = ALTO / 2 - 75

        # Dibujar imagen según el número de estrellas obtenidas
        if self.estrellas_obtenidas == 0:
            arcade.draw_texture_rectangle(x, y, 180, 100, arcade.load_texture("Recursos/Estrellas/Star0.png"))
        elif self.estrellas_obtenidas == 1:
            arcade.draw_texture_rectangle(x, y, 180, 100, arcade.load_texture("Recursos/Estrellas/Star1.png"))
        elif self.estrellas_obtenidas == 2:
            arcade.draw_texture_rectangle(x, y, 180, 100, arcade.load_texture("Recursos/Estrellas/Stars2.png"))
        elif self.estrellas_obtenidas == 3:
            arcade.draw_texture_rectangle(x, y, 180, 100, arcade.load_texture("Recursos/Estrellas/Stars3.png"))


    def on_mouse_press(self, x, y, button, modifiers):
        if self.boton_menu.esta_pulsado(x, y):
            menu_view = InicioVentana()
            self.window.show_view(menu_view)
        elif self.boton_reinicioJuego.esta_pulsado(x, y):
            nivel_view = self.nivel_class()
            self.window.show_view(nivel_view)
        elif self.boton_rNiveles.esta_pulsado(x, y):
            from Niveles.mainNiveles import NivelesVentana
            niveles_view = NivelesVentana()
            self.window.show_view(niveles_view)
        elif self.boton_salir.esta_pulsado(x, y):
            arcade.close_window()
    
    def on_draw(self):
        self.dibujar_Final()
        self.dibujar_estrellas()


class Final_nivel1(FinalBase):
    def __init__(self, estrellas_obtenidas):
        super().__init__("Recursos/Fondos/FIN NIVEL 1.png", estrellas_obtenidas)

class Final_nivel2(FinalBase):
    def __init__(self, estrellas_obtenidas):
        super().__init__("Recursos/Fondos/FIN NIVEL 2.png", estrellas_obtenidas)

class Final_nivel3(FinalBase):
    def __init__(self, estrellas_obtenidas):
        super().__init__("Recursos/Fondos/FIN NIVEL 2.png", estrellas_obtenidas)