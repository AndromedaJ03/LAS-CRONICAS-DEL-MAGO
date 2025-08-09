import arcade

ANCHO = 1000
ALTO = 600
TITULO = "Las Crónicas del Mago"

######################## BOTONES #################3

class Boton(arcade.Sprite):
    def __init__(self, imagen, x, y, ancho, alto):
        super().__init__(imagen)
        self.center_x = x
        self.center_y = y
        self.width = ancho
        self.height = alto

    def esta_pulsado(self, x, y):
        return self.left <= x <= self.right and self.bottom <= y <= self.top
    
################# SONIDO ###################

class ControlSonido:
    def __init__(self, path_sonido):
        self.sonido = arcade.Sound(path_sonido)
        self.sonido.play(volume=0.5, loop=True)
        self.sonido_activado = True
    
#################### Ventana Prinicipal  ##################

class InicioVentana(arcade.View):
    def __init__(self):
        super().__init__()
        self.controlador_sonido = ControlSonido("Recursos/Sonidos/Musica de Fondo.mp3")
        self.reproducir_sonido = True
        self.fondo = None
        self.sonido_activado = True
        self.boton_play = None
        self.boton_salir = None
        self.boton_instr = None

    def on_show(self):
        self.fondo = arcade.load_texture("Recursos/Fondos/INICIO.png")
        self.boton_play = Boton("Recursos/Botones/Play.png", ANCHO / 2, ALTO / 2 - 100, 280, 60)
        self.boton_salir = Boton("Recursos/Botones/Salir.png", ANCHO/2+450, ALTO/2+250,80,80)
        self.boton_instr = Boton("Recursos/Botones/Instrucciones.png", ANCHO / 2, ALTO / 2 - 180, 200, 50)
      

    def on_draw(self):
        arcade.start_render()
        # Dibuja el fondo
        arcade.draw_texture_rectangle(ANCHO // 2, ALTO // 2, ANCHO , ALTO, self.fondo)
        # Dibujar Botones
        self.boton_play.draw()
        self.boton_salir.draw()
        self.boton_instr.draw()

    def on_mouse_press(self, x, y, button, modifiers):
        # Verifica si el boton {} wsta pulsado
        if self.boton_play.esta_pulsado(x, y):
            niveles_view = NivelesVentana()
            self.window.show_view(niveles_view)
        
        elif self.boton_instr.esta_pulsado(x, y):
            from Instr import instr_Ventana1
            instr_view = instr_Ventana1()
            self.window.show_view(instr_view)

        elif self.boton_salir.esta_pulsado(x,y):
            arcade.close_window()

############### Instrucciones #################################333

class InstruccionesBase(arcade.View):
    def __init__(self, instr_path, salir_path, menu_path):
        super().__init__()
        self.instr_textura = arcade.load_texture(instr_path)
        self.boton_salir = Boton(salir_path, ANCHO/2+450, ALTO/2+250, 80, 80)
        self.boton_menu = Boton(menu_path, ANCHO/2-450, ALTO/2+250, 80, 80)

    def dibujar_instrucciones(self):
        arcade.start_render()
        arcade.draw_texture_rectangle(ANCHO // 2, ALTO // 2, ANCHO, ALTO, self.instr_textura)
        self.boton_salir.draw()
        self.boton_menu.draw()

    def on_mouse_press(self, x, y, button, modifiers):
        if self.boton_menu.esta_pulsado(x, y):
            print("Usuario ha seleccionado ir al menú principal")
            menu_view = InicioVentana()
            self.window.show_view(menu_view)
        elif self.boton_salir.esta_pulsado(x, y):
            arcade.close_window()

###################### ventana principal Niveles ###############

class NivelesVentana(arcade.View):
    def __init__(self):
        super().__init__()
        self.fondo_niveles = None
        self.boton_nivel1 = None
        self.boton_nivel2 = None
        self.boton_nivel3 = None
        self.boton_menu = None

    def on_show(self):
        self.fondo_niveles = arcade.load_texture("Recursos/Fondos/NIVELES.png")
        self.boton_nivel1 = Boton("Recursos/Botones/Nivel1.png", ANCHO / 6, ALTO / 2 + 50, 200,60)
        self.boton_nivel2 = Boton("Recursos/Botones/Nivel2.png", ANCHO  / 2, ALTO/ 2 + 50, 200,60)
        self.boton_nivel3 = Boton("Recursos/Botones/Nivel3.png", ANCHO  / 2 + 330, ALTO / 2 + 50, 200,60)
        self.boton_menu = Boton("Recursos/Botones/Menu.png", ANCHO/2+450, ALTO/2+250,80,80)

    def on_draw(self):
       
        arcade.start_render()
        #FONDO
        arcade.draw_texture_rectangle(ANCHO  // 2, ALTO // 2, ANCHO , ALTO, self.fondo_niveles)
        #Botones
        self.boton_nivel1.draw()
        self.boton_nivel2.draw()
        self.boton_nivel3.draw()
        self.boton_menu.draw()

    def on_mouse_press(self, x, y, button, modifiers):
        if self.boton_menu.esta_pulsado(x, y):
            print("Usuaurio ha seleccionado ir a menu principal")
            from mainGame import InicioVentana
            menu_view = InicioVentana()
            self.window.show_view(menu_view)

        elif self.boton_nivel1.esta_pulsado(x,y):
            from Niveles.Niveles import Nivel1
            nivel1_view = Nivel1()
            self.window.show_view(nivel1_view)
    
        elif self.boton_nivel2.esta_pulsado(x,y):
            print("Usuario ha seleccionado el Nivel 2")
            # Lógica para iniciar el Nivel 2
            from Niveles.Niveles import Nivel2
            nivel2_view = Nivel2()
            self.window.show_view(nivel2_view)


        elif self.boton_nivel3.esta_pulsado(x,y):
            print("Usuario ha seleccionado el Nivel 3")
            from Niveles.Niveles import Nivel3
            nivel3_view = Nivel3()
            self.window.show_view(nivel3_view)


def main():
    window = arcade.Window(ANCHO , ALTO, TITULO )
    inicio_view = InicioVentana()
    window.show_view(inicio_view)

    
    arcade.run()

if __name__ == "__main__":
    main()

