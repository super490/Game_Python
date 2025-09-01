import keyboard
import os

# --- 1. Configuración del mapa y emoticones ---
EMOJI_MAPA = {
    "#": "🧱",    # Paredes como ladrillos de un entorno digital
    "P": "💻",    # Jugador como un programador
    " ": "░░",    # Camino como un circuito
    "E": "🌍",    # Meta como el mundo
}

MAPA = [
    "#######################################",
    "#💻#   #   #   # # #   #   # #    #    #",
    "#  ## ### ### # # # ### ### #### # ## #",
    "#   # #   #   #   # #  ##   #   #   # #",
    "# # # # # # # ### # # ### # # # # # # #",
    "# #   #   # # #   # # #   # # #   # # #",
    "### # # # # # # # # # # # # # # # ### #",
    "#   # # #     # # # #   #   # # # #   #",
    "# # # # # ### # # # # # ### ### # # # #",
    "# # #   # #           #   #   # # # # #",
    "# # ##### # # ### ### # # ##### # # # #",
    "# #   # # # # #       # #          #🌍 #",
    "#######################################"
]

# Convertimos el mapa a una lista de listas para poder modificarlo
mapa_modificable = [list(fila) for fila in MAPA]

# Posición inicial del jugador (fila, columna)
posicion_jugador = [1, 1] 

# --- Lógica del juego ---
def mostrar_mapa():
    """Limpia la consola y muestra el mapa actual usando emoticones."""
    os.system('cls' if os.name == 'nt' else 'clear')
    for fila in mapa_modificable:
        fila_con_emojis = [EMOJI_MAPA.get(tile, tile) for tile in fila]
        print("".join(fila_con_emojis))

# --- Lógica del juego ---
def mover_jugador(dx, dy):
    """
    Mueve al jugador en la dirección especificada (dx, dy).
    Verifica si el movimiento es válido.
    """
    global posicion_jugador

    nueva_pos_x = posicion_jugador[0] + dx
    nueva_pos_y = posicion_jugador[1] + dy
    
    # Verificamos los límites del mapa
    if 0 <= nueva_pos_x < len(mapa_modificable) and 0 <= nueva_pos_y < len(mapa_modificable[0]):
        
        proximo_bloque = mapa_modificable[nueva_pos_x][nueva_pos_y]

        # Verificamos si no es una pared
        if proximo_bloque != '#':
            
            # Borramos la posición anterior del jugador
            mapa_modificable[posicion_jugador[0]][posicion_jugador[1]] = ' '
            
            # Actualizamos la posición del jugador
            posicion_jugador = [nueva_pos_x, nueva_pos_y]
            mapa_modificable[posicion_jugador[0]][posicion_jugador[1]] = 'P'
            
            # Verificamos si el jugador ha ganado
            if proximo_bloque in ('E', '🌍'): 
                mostrar_mapa()  
                print("Te conectaste a internet")
                print("🎮 Juego finalizado. ¡Hasta la próxima!")
                print("Cierra la terminal y vuelve a iniciar para comenzar a jugar otra vez")
                keyboard.unhook_all()
                exit(0)
                
            mostrar_mapa() 

# --- Bucle principal y entrada del teclado ---
def on_key_event(event):
    """Función que se ejecuta cada vez que se presiona una tecla."""
    # Convertimos el nombre de la tecla a minúsculas para que no importe si es mayúscula o minúscula
    key_name = event.name.lower()
    
    if key_name == 'w':
        mover_jugador(-1, 0) # Arriba
    elif key_name == 's':
        mover_jugador(1, 0)  # Abajo
    elif key_name == 'a':
        mover_jugador(0, -1) # Izquierda
    elif key_name == 'd':
        mover_jugador(0, 1)  # Derecha
    elif key_name == 'esc':
        print("\n¡Programa terminado!")
        keyboard.unhook_all()
        exit()

# def on_key_event(event):
#     """Función que se ejecuta cada vez que se presiona una tecla."""
#     if event.name == 'up':
#         mover_jugador(-1, 0) # Arriba
#     elif event.name == 'down':
#         mover_jugador(1, 0)  # Abajo
#     elif event.name == 'left':
#         mover_jugador(0, -1) # Izquierda
#     elif event.name == 'right':
#         mover_jugador(0, 1)  # Derecha
#     elif event.name == 'esc':
#         print("\n¡Programa terminado!")
#         keyboard.unhook_all()
#         exit()

# Bucle principal del juego
if __name__ == "__main__":
    print("Presiona ESC para desconectarte.")
    
    mostrar_mapa()
    
    # Registramos los eventos de teclado de manera no bloqueante
    keyboard.on_press(on_key_event)
    
    # Mantenemos el programa en ejecución hasta que se presione ESC
    keyboard.wait('esc')