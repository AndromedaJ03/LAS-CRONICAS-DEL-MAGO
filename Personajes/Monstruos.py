import arcade
import random

ANCHO = 1000
ALTO = 600

class Monstruos(arcade.Sprite):
    def __init__(self, texturas_path):
        super().__init__()
        self.center_x = random.randint(ANCHO + 20, ANCHO + 120)
        self.center_y = random.randint(150, 400)
        self.scale = 0.12
        self.texturas_ataque = []
        self.change_x = 0.5

        self.porcentaje_vida = 100
        self.ataques_recibidos = 0

        self.ha_colisionado = False

        self.current_frame = 0
        self.frame_count = 0
        self.frames_per_image = 9

        for i in range(9):
            textura = arcade.load_texture(f"Recursos/Monstruos/{texturas_path}/Run_00{i}.png")
            self.texturas_ataque.append(textura)
    
    
    def recibir_ataque(self):
        self.ataques_recibidos += 1
        if self.ataques_recibidos == 1:
            self.porcentaje_vida -= 35  
        elif self.ataques_recibidos == 2:
            self.porcentaje_vida -= 35
        elif self.ataques_recibidos == 5:
            self.porcentaje_vida -= 30  
        
        if self.porcentaje_vida <= 0:
            self.porcentaje_vida = 0  # Asegúrate de que la vida no sea negativa
    
    
    def resetear_vida(self):
        self.porcentaje_vida = 100
        self.ataques_recibidos = 0

    def reset_position(self):
        self.center_x = ANCHO + 20
        self.center_y = random.randint(150, 400)
    
    def barra_vida_pormonstruo(self):
        # Dimensiones de la barra de vida del Monstruo
        ancho_barra = 50
        alto_barra = 5

        # Calcula el ancho del rectángulo de la barra de vida en función del porcentaje de vida del Monstruo
        ancho_relleno = (self.porcentaje_vida / 100) * ancho_barra

        # Coordenadas para dibujar la barra de vida
        x = self.center_x - ancho_barra / 2
        y = self.center_y + + 40 #self.height / 2 

        # Dibuja el rectángulo que representa el porcentaje de vida actual del Monstruo
        arcade.draw_rectangle_filled(x + ancho_relleno / 2, y,
                                     ancho_relleno, alto_barra, arcade.color.RED)
    
    def update(self):
            self.center_x -= self.change_x

            if self.center_x < -20:
                self.reset_position()

            self.texture = self.texturas_ataque[self.current_frame]
            self.set_position(self.center_x, self.center_y)

            self.frame_count += 1
            if self.frame_count >= self.frames_per_image:
                self.frame_count = 0
                self.current_frame += 1
                if self.current_frame >= len(self.texturas_ataque):
                    self.current_frame = 0
            
            self.barra_vida_pormonstruo()

class Golems(Monstruos):
    def __init__(self):
        super().__init__("Golems")

class Orcos(Monstruos):
    def __init__(self):
        super().__init__("Orcos")
    
    def recibir_ataque(self):
        self.ataques_recibidos += 1
        if self.ataques_recibidos == 1:
            self.porcentaje_vida -= 20
        elif self.ataques_recibidos == 2:
            self.porcentaje_vida -= 20
        elif self.ataques_recibidos == 4:
            self.porcentaje_vida -= 30
        elif self.ataques_recibidos == 6:
            self.porcentaje_vida -= 30
        
        if self.porcentaje_vida <= 0:
            self.porcentaje_vida = 0
    
class Asesinos(Monstruos):
    def __init__(self):
        super().__init__("Asesinos")
        self.change_x = 0.8  # Velocidad diferente para los Asesinos
    
