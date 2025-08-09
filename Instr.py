from mainGame import InstruccionesBase, Boton

ANCHO = 1000
ALTO = 600

class instr_Ventana1(InstruccionesBase):
    def __init__(self):
        super().__init__("Recursos/Fondos/Instr1_bg.png", "Recursos/Botones/Salir.png", "Recursos/Botones/Menu.png")
        self.boton_siguiente = Boton("Recursos/Botones/Siguiente.png", ANCHO/2+450, ALTO/2-250, 80, 80)

    def on_draw(self):
        self.dibujar_instrucciones()
        self.boton_siguiente.draw()

    def on_mouse_press(self, x, y, button, modifiers):
        super().on_mouse_press(x, y, button, modifiers)
        if self.boton_siguiente.esta_pulsado(x, y):
            print("Usuario ha seleccionado ir a la siguiente ventana de instrucciones")
            instr2_view = instr_Ventana2()
            self.window.show_view(instr2_view)

class instr_Ventana2(InstruccionesBase):
    def __init__(self):
        super().__init__("Recursos/Fondos/Instr2_bg.png", "Recursos/Botones/Salir.png", "Recursos/Botones/Menu.png")
        self.boton_atras = Boton("Recursos/Botones/Atras.png", ANCHO/2-450, ALTO/2-250, 80, 80)

    def on_draw(self):
        self.dibujar_instrucciones()
        self.boton_atras.draw()

    def on_mouse_press(self, x, y, button, modifiers):
        super().on_mouse_press(x, y, button, modifiers)
        if self.boton_atras.esta_pulsado(x, y):
            instr1_view = instr_Ventana1()
            self.window.show_view(instr1_view)