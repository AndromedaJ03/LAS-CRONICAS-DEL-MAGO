import arcade
import random
from Personajes.Aldeana import Aldeana
from Personajes.Mago import Mago,Rayo
from mainGame import Boton
from Personajes.Monstruos import Golems,Orcos,Asesinos
from Pausa.MainPausar import Pausar
from FinalJuego.mainFinal import Final_nivel1,Final_nivel2, Final_nivel3

ANCHO = 1000
ALTO = 600

class Nivel(arcade.View):
    def __init__(self, fondo_path, Num_Enemigos, tiempo_entre_Enemigos, limite_enemigos, EnemigoClass, PausarClass):
        super().__init__()
        self.fondo = arcade.load_texture(fondo_path)
        self.boton_pausa = None
        self.aldeana = Aldeana()
        self.enemigos = arcade.SpriteList()
        self.Num_Enemigos = Num_Enemigos
        self.tiempo_entre_Enemigos = tiempo_entre_Enemigos
        self.EnemigoClass = EnemigoClass
        self.PausarClass = PausarClass
        self.tiempo_transcurrido = 0
        self.limite_enemigos = limite_enemigos
        self.enemigos_eliminados= 0

        self.sonido_muerteMonstruo = arcade.load_sound("Recursos/Sonidos/MuerteMounstros.wav")
        self.sonido_Golems= arcade.load_sound("Recursos/Sonidos/GolemsSound.wav")
        self.sonido_Orcos = arcade.load_sound("Recursos/Sonidos/OrcosSound.wav")
        self.sonido_Asesinos= arcade.load_sound("Recursos/Sonidos/AsesinosSound.wav")

        #self.ha_colisionado = False

        self.estrellas_obtenidas = 0


    def setup(self):
        self.boton_pausa = Boton("Recursos/Botones/Pausa.png", ANCHO/2-450, ALTO/2+250, 80, 80)
        for _ in range(self.Num_Enemigos):
            enemigo = self.EnemigoClass()
            self.enemigos.append(enemigo)
        
        self.mago = Mago(ANCHO // 2, ALTO // 2, self.enemigos)

    def on_show(self):
        self.setup()


    def on_draw(self):
        arcade.start_render()
        arcade.draw_texture_rectangle(ANCHO // 2, ALTO // 2, ANCHO, ALTO, self.fondo)
        self.boton_pausa.draw()
        self.aldeana.draw()
        self.mago.draw()
        self.enemigos.draw()

        if self.mago.rayo_visible:
            self.mago.rayo.draw()
        
        self.mago.barra_vida_mago()
        
        for monstruo in self.enemigos:
            monstruo.barra_vida_pormonstruo()
        
        # Impresión de la puntuación en el lado derecho superior de la ventana
        arcade.draw_text(f"{self.mago.puntuacion}", ANCHO/2 - 53, ALTO/6 - 58,
                         arcade.color.WHITE, font_size=25, anchor_x="right", anchor_y="top")
        
        arcade.draw_text(f"{self.enemigos_eliminados}", ANCHO/2 + 220, ALTO/2 + 280,
                         arcade.color.WHITE, font_size=25, anchor_x="right", anchor_y="top")


    def on_mouse_press(self, x, y, button, modifiers):
        if self.boton_pausa.esta_pulsado(x, y):
            pausa_view = self.PausarClass()
            self.window.show_view(pausa_view)
    
    def colision_monstruo_mago(self):
        for monstruo in self.enemigos:
            if self.mago.collides_with_sprite(monstruo) and not monstruo.ha_colisionado:
                monstruo.ha_colisionado = True
                if isinstance(monstruo, Golems):
                    self.mago.recibir_ataque_mago(tipo_enemigo="Golems")
                    arcade.play_sound(self.sonido_Golems)
                elif isinstance(monstruo, Orcos):
                    self.mago.recibir_ataque_mago(tipo_enemigo="Orcos")
                    arcade.play_sound(self.sonido_Orcos) 
                elif isinstance(monstruo, Asesinos):
                    self.mago.recibir_ataque_mago(tipo_enemigo="Asesinos")
                    arcade.play_sound(self.sonido_Asesinos) 
                    
    
    def colision_aldeana_monstruo(self):
        for monstruo in self.enemigos:
            if self.aldeana.collides_with_sprite(monstruo) and not monstruo.ha_colisionado:
                monstruo.ha_colisionado = True
                self.mago.recibir_ataque_mago(cantidad_ataque=2)  # Disminuir la vida del mago
                self.mago.puntuacion -=10
    
    def calcular_estrellas(self):

        if self.mago.porcentaje_vida_mago >= 80:
            self.mago.puntuacion += 20
        elif 60 <= self.mago.porcentaje_vida_mago < 80:
            self.mago.puntuacion += 10

        # Cálculo de estrellas según la puntuación obtenida
        porcentaje = (self.mago.puntuacion / self.puntuacion_maxima) * 100

        if porcentaje >= 90:
            self.estrellas_obtenidas = 3
        elif 70 <= porcentaje < 90:
            self.estrellas_obtenidas = 2
        elif 50 <= porcentaje < 70:
            self.estrellas_obtenidas = 1
        else:
            self.estrellas_obtenidas = 0
    
    def juegoTerminado(self):
        if self.mago.porcentaje_vida_mago <= 0:
            self.mago.muerte_mago()
            self.calcular_estrellas()
            final_nivel_view = Final_nivel1(self.estrellas_obtenidas)
            self.window.show_view(final_nivel_view)
    
        # Comprueba si se alcanzó el límite de enemigos eliminados
        if self.enemigos_eliminados >= self.limite_enemigos:
            self.calcular_estrellas()
            final_nivel1_view = Final_nivel1(self.estrellas_obtenidas)
            self.window.show_view(final_nivel1_view)


    def update(self, delta_time):
        self.aldeana.update()
        self.mago.update()
        self.enemigos.update()

        for monstruo in self.enemigos:
            monstruo.update()

        self.tiempo_transcurrido += delta_time

        if self.tiempo_transcurrido >= self.tiempo_entre_Enemigos:
            cantidad_de_enemigos = random.randint(1, 2)
            for _ in range(cantidad_de_enemigos):
                enemigo = self.EnemigoClass()
                self.enemigos.append(enemigo)

            self.tiempo_transcurrido = 0
    
        # Verificar colisiones con los monstruos
        for monstruo in self.enemigos:
            if self.mago.rayo_visible and self.mago.rayo.collides_with_sprite(monstruo):
                monstruo.recibir_ataque()
                print("el monstruo tiene de vida,", monstruo.porcentaje_vida)
                if monstruo.porcentaje_vida <=0:
                    self.enemigos_eliminados +=1
                    arcade.play_sound(self.sonido_muerteMonstruo)
                    self.enemigos.remove(monstruo)  # Eliminar el monstruo de la lista de monstruos
                    self.mago.puntuacion += 20
        
        self.colision_monstruo_mago()
        self.colision_aldeana_monstruo()
        self.juegoTerminado()

    def on_key_press(self, key, modifiers):
        if key == arcade.key.UP:
            self.mago.change_y = self.mago.velocidad
        elif key == arcade.key.DOWN:
            self.mago.change_y = -self.mago.velocidad
        elif key == arcade.key.LEFT:
            self.mago.change_x = -self.mago.velocidad
        elif key == arcade.key.RIGHT:
            self.mago.change_x = self.mago.velocidad
        elif key == arcade.key.SPACE:
            self.mago.atacar()

    def on_key_release(self, key, modifiers):
        if key in [arcade.key.UP, arcade.key.DOWN]:
            self.mago.change_y = 0
        elif key in [arcade.key.LEFT, arcade.key.RIGHT]:
            self.mago.change_x = 0


class Nivel1(Nivel):
    def __init__(self):
        super().__init__("Recursos/Fondos/NIVEL 1 bg.png", 11, 2, 40, Golems, Pausar_nivel1)
        self.puntuacion_maxima = 400
    
class Nivel2(Nivel):
    def __init__(self):
        super().__init__("Recursos/Fondos/NIVEL 2 bg.png", 11, 2, 50, Orcos, Pausar_nivel2)
        self.puntuacion_maxima = 500

class Nivel3(Nivel):
    def __init__(self):
        super().__init__("Recursos/Fondos/Nivel 3 bg.png", 7, 2, 60, Asesinos, Pausar_nivel3)
        self.puntuacion_maxima = 600
    
class Pausar_nivel1(Pausar):
    def __init__(self):
        super().__init__("Recursos/Fondos/Pausa_n1.png", Nivel1)

class Pausar_nivel2(Pausar):
    def __init__(self):
        super().__init__("Recursos/Fondos/Pausa_n2.png", Nivel2)

class Pausar_nivel3(Pausar):
    def __init__(self):
        super().__init__("Recursos/Fondos/Pausa_n3.png", Nivel3)