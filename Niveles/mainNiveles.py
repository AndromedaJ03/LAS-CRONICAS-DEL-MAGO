import arcade
from mainGame import Boton
from Niveles.Niveles import Nivel1,Nivel2,Nivel3

ANCHO  = 1000
ALTO = 600

########## VENTANA LISTA DE NIVELES ############################################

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
            nivel1_view = Nivel1()
            self.window.show_view(nivel1_view)
    
        elif self.boton_nivel2.esta_pulsado(x,y):
            print("Usuario ha seleccionado el Nivel 2")
            # Lógica para iniciar el Nivel 2
            nivel2_view = Nivel2()
            self.window.show_view(nivel2_view)


        elif self.boton_nivel3.esta_pulsado(x,y):
            print("Usuario ha seleccionado el Nivel 3")
            nivel3_view = Nivel3()
            self.window.show_view(nivel3_view)