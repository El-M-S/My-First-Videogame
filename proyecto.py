#!/usr/bin/python3
import pygame
import sys

pygame.init()
ancho, alto = 1820, 980
pantalla = pygame.display.set_mode((ancho, alto))
reloj = pygame.time.Clock()

# --- CARGA DE IMÁGENES ---
imagen_original = pygame.image.load("personaje.png").convert_alpha()
imagen_fondo = pygame.image.load("fondo.jpeg").convert()
imagen_fondo = pygame.transform.scale(imagen_fondo, (imagen_fondo.get_width(), alto))

T_NORMAL, T_PEQUE = 175, 130
t_ancho, t_alto = T_NORMAL, T_NORMAL

# --- VARIABLES DE FÍSICAS ---
suelo_y = 805
jugador = pygame.Rect(100, suelo_y, T_NORMAL, T_NORMAL)
velocidad_base = 10
desplazamiento_x = 0
velocidad_y = 0
gravedad = 1.2
potencia_salto = -28
en_suelo = True

# --- NUEVAS VARIABLES PARA EL DASH ---
dash_potencia = 50
dash_duracion = 5
dash_contador = 0
esta_dasheando = False

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    keys = pygame.key.get_pressed()
    # 3. LÓGICA DE ACTIVACIÓN DEL DASH
    if keys[pygame.K_LSHIFT] and not esta_dasheando:
        esta_dasheando = True
        dash_contador = dash_duracion

    # 4. CÁLCULO DE VELOCIDAD ACTUAL
    if esta_dasheando:
        v_actual = dash_potencia
        dash_contador -= 1
        if dash_contador <= 0:
            esta_dasheando = False
    else:
        v_actual = velocidad_base

    if keys[pygame.K_a]: jugador.x -= v_actual
    if keys[pygame.K_d]: jugador.x += v_actual

    # 5. LÓGICA DE CÁMARA
    centro_pantalla = ancho // 2
    distancia_al_centro = jugador.x - centro_pantalla
    desplazamiento_x += distancia_al_centro
    jugador.x = centro_pantalla

    # 6. SALTO Y GRAVEDAD
    if keys[pygame.K_w] and en_suelo:
        velocidad_y = potencia_salto
        en_suelo = False
    
    velocidad_y += gravedad
    jugador.y += velocidad_y

    # 7. LÓGICA DE TAMAÑO
    if keys[pygame.K_s]:
        if t_alto == T_NORMAL: jugador.y += (T_NORMAL - T_PEQUE)
        t_ancho, t_alto = T_PEQUE, T_PEQUE
    else:
        if t_alto == T_PEQUE: jugador.y -= (T_NORMAL - T_PEQUE)
        t_ancho, t_alto = T_NORMAL, T_NORMAL

    # 8. SUELO
    nivel_suelo_actual = suelo_y + (T_NORMAL - T_PEQUE) if keys[pygame.K_s] else suelo_y
    if jugador.y >= nivel_suelo_actual:
        jugador.y = nivel_suelo_actual
        velocidad_y = 0
        en_suelo = True

    # 9. DIBUJAR
    ancho_f = imagen_fondo.get_width()
    rel_x = desplazamiento_x % ancho_f
    pantalla.blit(imagen_fondo, (-rel_x, 0))
    if rel_x > 0:
        pantalla.blit(imagen_fondo, (ancho_f - rel_x, 0))
    else:
        pantalla.blit(imagen_fondo, (-ancho_f - rel_x, 0))

    imagen_jugador_actual = pygame.transform.scale(imagen_original, (t_ancho, t_alto))
    pantalla.blit(imagen_jugador_actual, (jugador.x - t_ancho//2, jugador.y))

    pygame.display.flip()
    reloj.tick(60)
