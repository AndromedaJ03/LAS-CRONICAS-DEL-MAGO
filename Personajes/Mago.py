import arcade
from Personajes.Aldeana import Aldeana

ANCHO = 1000
ALTO = 600

class Mago(arcade.Sprite):
    def __init__(self, center_x, center_y, enemigos):
        super().__init__()
        self.center_x = center_x
        self.center_y = center_y
        self.velocidad = 2
        self.atacando = False
        self.herido = False
        self.muerto = False
        self.texturas_arriba = []  # Lista de texturas para la animación hacia arriba
        self.texturas_abajo = []  # Lista de texturas para la animación hacia abajo
        self.texturas_izq = []  # Lista de texturas para la animación hacia la izquierda
        self.texturas_der = []  # Lista de texturas para la animación hacia la derecha
        self.texturas_ataque = [] #Lista ataque
        self.texturas_herido = []
        self.texturas_muerto = [] 
        self.texturas_inactivo = []  # Estado inicial del Mago
        self.current_frame = 0  # Frame actual de la animación
        self.frame_count = 0  # Número total de frames
        self.frames_per_image = 5  # Cantidad de frames por imagen
        self.frames_per_atk = 5  # Cantidad de frames por imagen
        self.scale = 0.2  # Cambiar la escala del sprite
        self.limite_x_min = 200
        self.limite_x_max = 600
        self.limite_y_min = 120
        self.limite_y_max = 400
        self.rayo_visible = False
        self.rayo= Rayo(center_x, center_y)
        self.aldeana= Aldeana()

        self.sonido_varita = arcade.load_sound("Recursos/Sonidos/magicspell.wav")

        self.puntuacion=0
        self.porcentaje_vida_mago = 100


        # Cargar las imágenes de la animación hacia arriba
        for i in range(5):
            textura = arcade.load_texture(f"Recursos/Mago/7_DIE_00{i}.png")
            self.texturas_muerto.append(textura)

            textura = arcade.load_texture(f"Recursos/Mago/6_HURT_00{i}.png")
            self.texturas_herido.append(textura)

            textura = arcade.load_texture(f"Recursos/Mago/5_ATTACK_00{i}.png")
            self.texturas_ataque.append(textura)

            textura = arcade.load_texture(f"Recursos/Mago/2_WALK_00{i}.png")
            self.texturas_arriba.append(textura)

            textura = arcade.load_texture(f"Recursos/Mago/2_WALK_00{i}.png")
            self.texturas_abajo.append(textura)

            textura = arcade.load_texture(f"Recursos/Mago/8_WALKizq_00{i}.png")
            self.texturas_izq.append(textura)

            textura = arcade.load_texture(f"Recursos/Mago/2_WALK_00{i}.png")
            self.texturas_der.append(textura)

            textura = arcade.load_texture(f"Recursos/Mago/1_IDLE_00{i}.png")
            self.texturas_inactivo.append(textura)
    
    def atacar(self):
        self.atacando = True
        self.current_frame = 0
        arcade.play_sound(self.sonido_varita)

    def recibir_ataque_mago(self, cantidad_ataque=0.8, tipo_enemigo="default"):
            self.herido = True
            self.current_frame = 0
            if tipo_enemigo == "Golems":
                cantidad_ataque *= 1  #Los Golems causan 1.5 veces más daño
            self.porcentaje_vida_mago -= cantidad_ataque 
            if self.porcentaje_vida_mago <= 0:
                self.porcentaje_vida_mago = 0  # Asegurar que la vida no sea negativa
            self.puntuacion -= 5
    
    def muerte_mago(self):
        self.muerto = True
        self.current_frame = 0
    
    def ataque_exitoso(self):
        self.puntuacion +=10
    
    def resetear_vida(self):
        self.puntuacion=0
        self.porcentaje_vida_mago = 100
    
    def barra_vida_mago(self):
        # Dimensiones de la barra de vida del Mago
        ancho_barra = 150
        alto_barra = 20

        # Calcula el ancho del rectángulo de la barra de vida en función del porcentaje de vida del Mago
        ancho_relleno = (self.porcentaje_vida_mago / 100) * ancho_barra

        # Coordenadas para dibujar la barra de vida
        x = 210
        y = ALTO - 15

        # Dibuja el borde de la barra de vida del Mago
        arcade.draw_rectangle_outline(x + ancho_barra / 2, y - alto_barra / 2,
                                      ancho_barra, alto_barra, arcade.color.WHITE, 2)

        # Dibuja el rectángulo que representa el porcentaje de vida actual del Mago
        arcade.draw_rectangle_filled(x + ancho_relleno / 2, y - alto_barra / 2,
                                     ancho_relleno, alto_barra, arcade.color.GREEN)

    def update(self):
        self.center_y += self.change_y
        self.center_x += self.change_x

        # Actualizar la animación del sprite
        if self.change_y > 0:
            self.texture = self.texturas_arriba[self.current_frame]  # Cambiar a la imagen correspondiente de la animación hacia arriba
        elif self.change_y < 0:
            self.texture = self.texturas_abajo[self.current_frame]  # Cambiar a la imagen correspondiente de la animación hacia abajo
        elif self.change_x < 0:
            self.texture = self.texturas_izq[self.current_frame]  # Cambiar a la imagen correspondiente de la animación hacia la izquierda
        elif self.change_x > 0:
            self.texture = self.texturas_der[self.current_frame]  # Cambiar a la imagen correspondiente de la animación hacia la derecha
        else:
            self.texture = self.texturas_inactivo[self.current_frame]
        
        self.frame_count += 1
        if self.frame_count >= self.frames_per_image:
            self.frame_count = 0
            self.current_frame += 1
            if self.current_frame >= len(self.texturas_arriba):
                self.current_frame = 0
            elif self.current_frame >= len(self.texturas_abajo):
                self.current_frame = 0
            elif self.current_frame >= len(self.texturas_izq):
                self.current_frame = 0
            elif self.current_frame >= len(self.texturas_der):
                self.current_frame = 0
        
        if self.atacando:
            self.texture = self.texturas_ataque[self.current_frame]  # Cambiar a la imagen correspondiente de la animación de ataque
            self.frame_count += 1
            if self.frame_count >= self.frames_per_atk:
                self.frame_count = 0
                self.current_frame += 1
                if self.current_frame >= len(self.texturas_ataque):
                    self.current_frame = 0
                    self.atacando = False  # Finalizar la animación de ataque
                    self.rayo.current_frame =0
        
        if self.herido:
            self.texture = self.texturas_herido[self.current_frame]  # Cambiar a la imagen correspondiente de la animación de ataque
            self.frame_count += 1
            if self.frame_count >= self.frames_per_atk:
                self.frame_count = 0
                self.current_frame += 1
                if self.current_frame >= len(self.texturas_herido):
                    self.current_frame = 0
                    self.herido = False 
        
        if self.muerto:
            self.texture = self.texturas_muerto[self.current_frame]  # Cambiar a la imagen correspondiente de la animación de ataque
            self.frame_count += 1
            if self.frame_count >= self.frames_per_atk:
                self.frame_count = 0
                self.current_frame += 1
                if self.current_frame >= len(self.texturas_muerto):
                    self.current_frame = 0
                    self.muerto = False 

        if self.atacando:
            self.rayo_visible = True
            self.rayo.center_x = self.center_x + 80  # Posicionar el rayo en el mismo centro que el mago
            self.rayo.center_y = self.center_y + 10
        else:
            self.rayo_visible = False
        
        self.rayo.update()
        
        if self.center_x > self.limite_x_max:
            self.center_x = self.limite_x_max
        elif self.center_x < self.limite_x_min:  
            self.center_x = self.limite_x_min
            
        if self.center_y > self.limite_y_max:
            self.center_y = self.limite_y_max
        elif self.center_y < self.limite_y_min:
            self.center_y = self.limite_y_min
        
        self.barra_vida_mago()
        #self.muerte_mago()

class Rayo(arcade.Sprite):
    def __init__(self, center_x, center_y):
        super().__init__()
        self.center_x = center_x 
        self.center_y = center_y
        self.texturas_rayo = []  # Lista de texturas para la animación del rayo
        self.current_frame = 0  # Frame actual de la animación
        self.frame_count = 0  # Número total de frames
        self.frames_per_image = 2  # Cantidad de frames por imagen
        self.scale = 0.2  # Cambiar la escala del sprite

        # Cargar las imágenes de la animación del rayo
        for i in range(5):
            textura = arcade.load_texture(f"Recursos/Mago/RayoVarita/Rayo_{i}.png")
            self.texturas_rayo.append(textura)

    def update(self):
        self.texture = self.texturas_rayo[self.current_frame]  # Cambiar a la imagen correspondiente de la animación del rayo
        #if self.frame_count == 0:  # Reproducir el sonido al comenzar la animación del rayo
           # arcade.play_sound(self.sonido_rayo)
        self.frame_count += 1
        if self.frame_count >= self.frames_per_image:
            self.frame_count = 0
            self.current_frame += 1
            if self.current_frame >= len(self.texturas_rayo):
                self.current_frame = 0