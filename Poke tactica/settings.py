# settings.py
import pygame
import os

# Configuración de pantalla
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
TILE_SIZE = 32
FPS = 60

# Colores
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)

# Rutas
BASE_PATH = os.path.dirname(__file__)

# Estados del juego
class GameStates:
    MENU = 'menu'
    MAP = 'map'
    BATTLE = 'battle'