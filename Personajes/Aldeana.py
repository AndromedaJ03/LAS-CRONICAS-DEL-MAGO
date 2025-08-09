import arcade

ANCHO = 1000
ALTO = 600

class Aldeana(arcade.Sprite):
    def __init__(self, scale=1):
        super().__init__()

        self.texture = arcade.load_texture("Recursos/Aldeana/Aldeana_walk.png")
        # Establecer la posición inicial del sprite
        self.center_x = 120
        self.center_y = 400
        self.scale = scale
        # Establecer la velocidad de movimiento del sprite
        self.change_y = 1
        self.vida_aldeana = 100
        self.puntuacion_aldeana= 0
        # Variables para controlar la animación
        self.current_frame = 0
        self.frame_count = 0
        self.frames_per_image = 4  # Ajusta este valor para cambiar la velocidad de la animación

    
    def recibir_ataque(self):
        self.vida_aldeana -= 10  # Reducir la vida de la aldeana cuando es atacada


    def update(self):
        # Actualizar la posición del sprite
        self.center_y += self.change_y

        # Cambiar la dirección del movimiento si se alcanza el límite superior o inferior
        if self.center_y < 200 or self.center_y > 420:
            self.change_y *= -1

        # Actualizar la animación del sprite
        self.frame_count += 1
        if self.frame_count >= self.frames_per_image:
            self.frame_count = 0
            self.current_frame += 1
            if self.current_frame >= 7:
                self.current_frame = 0
        

        self.texture = arcade.load_texture(f"Recursos/Aldeana/Aldeana_walk.png", x=self.current_frame * 128, y=0, width=128, height=128)
