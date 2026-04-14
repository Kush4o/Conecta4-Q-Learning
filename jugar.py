import pygame
import sys
import math
from env import Connect4Env
from agent import QLearningAgent

# Definición de colores (RGB)
BLUE = (0, 0, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)

# Configuraciones de la ventana
SQUARESIZE = 100
ROWS = 6
COLS = 7
WIDTH = COLS * SQUARESIZE
HEIGHT = (ROWS + 1) * SQUARESIZE
RADIUS = int(SQUARESIZE / 2 - 5)

def draw_board(screen, env):
    """Dibuja el tablero de Conecta 4 leyendo la matriz del entorno"""
    for c in range(COLS):
        for r in range(ROWS):
            # Dibujar el fondo azul
            pygame.draw.rect(screen, BLUE, (c*SQUARESIZE, r*SQUARESIZE + SQUARESIZE, SQUARESIZE, SQUARESIZE))
            # Dibujar los espacios vacíos (negros)
            pygame.draw.circle(screen, BLACK, (int(c*SQUARESIZE + SQUARESIZE/2), int(r*SQUARESIZE + SQUARESIZE + SQUARESIZE/2)), RADIUS)
            
    for c in range(COLS):
        for r in range(ROWS):
            # Dibujar las fichas rojas (Jugador 1)
            if env.board[r][c] == 1:
                pygame.draw.circle(screen, RED, (int(c*SQUARESIZE + SQUARESIZE/2), int(r*SQUARESIZE + SQUARESIZE + SQUARESIZE/2)), RADIUS)
            # Dibujar las fichas amarillas (Agente -1)
            elif env.board[r][c] == -1:
                pygame.draw.circle(screen, YELLOW, (int(c*SQUARESIZE + SQUARESIZE/2), int(r*SQUARESIZE + SQUARESIZE + SQUARESIZE/2)), RADIUS)
    pygame.display.update()

def play_gui():
    # Inicializar Pygame
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Conecta 4 - Q-Learning IA")
    font = pygame.font.SysFont("monospace", 75)
    
    # Inicializar entorno y agente
    env = Connect4Env()
    agent = QLearningAgent(epsilon=0.0) # Epsilon 0 para que no tome decisiones aleatorias
    state = env.reset()
    
    draw_board(screen, env)
    pygame.display.update()
    
    game_over = False
    turn = 1 # 1 para Humano, -1 para IA

    while not game_over:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                sys.exit()

            # Movimiento del mouse para animar la ficha en la parte superior
            if event.type == pygame.MOUSEMOTION:
                pygame.draw.rect(screen, BLACK, (0, 0, WIDTH, SQUARESIZE))
                posx = event.pos[0]
                if turn == 1:
                    pygame.draw.circle(screen, RED, (posx, int(SQUARESIZE/2)), RADIUS)
                pygame.display.update()

            # Click para soltar la ficha (Turno Humano)
            if event.type == pygame.MOUSEBUTTONDOWN and turn == 1:
                pygame.draw.rect(screen, BLACK, (0, 0, WIDTH, SQUARESIZE))
                posx = event.pos[0]
                col = int(math.floor(posx / SQUARESIZE))

                if col in env.get_valid_moves():
                    state, reward, done = env.step(col, 1)
                    
                    if done:
                        if reward == 1.0:
                            label = font.render("¡Ganaste!", 1, RED)
                        else:
                            label = font.render("¡Empate!", 1, BLUE)
                        screen.blit(label, (40, 10))
                        game_over = True

                    turn = -1
                    draw_board(screen, env)

        # Turno de la IA
        if turn == -1 and not game_over:
            pygame.time.wait(500) 
            valid_moves = env.get_valid_moves()
            action = agent.choose_action(state, valid_moves, is_training=False)
            state, reward, done = env.step(action, -1)

            if done:
                if reward == 1.0:
                    label = font.render("¡La IA Gana!", 1, YELLOW)
                else:
                    label = font.render("¡Empate!", 1, BLUE)
                screen.blit(label, (40, 10))
                game_over = True

            turn = 1
            draw_board(screen, env)

        if game_over:
            pygame.time.wait(3000) # Esperar 3 segundos antes de cerrar
            sys.exit()

if __name__ == "__main__":
    play_gui()