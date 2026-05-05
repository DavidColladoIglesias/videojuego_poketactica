
import pygame
from settings import TILE_SIZE, CURSOR_SPEED

class Cursor:
    def __init__(self, grid_width, grid_height):
        self.grid_x = 0
        self.grid_y = 0
        self.pixel_x = 0
        self.pixel_y = 0
        self.target_x = 0
        self.target_y = 0
        self.grid_width = grid_width
        self.grid_height = grid_height
        self.visible = True
        self.selected_unit = None
        
        # Animación de parpadeo
        self.blink_timer = 0
        self.blink_speed = 0.5
        
    def move(self, dx, dy):
        new_x = self.grid_x + dx
        new_y = self.grid_y + dy
        
        # Limitar al mapa
        if 0 <= new_x < self.grid_width:
            self.grid_x = new_x
            self.target_x = new_x * TILE_SIZE
            
        if 0 <= new_y < self.grid_height:
            self.grid_y = new_y
            self.target_y = new_y * TILE_SIZE
    
    def update(self, dt):
        # Animación de parpadeo
        self.blink_timer += dt
        if self.blink_timer >= self.blink_speed:
            self.blink_timer = 0
            self.visible = not self.visible
        
        # Movimiento suave
        self.pixel_x += (self.target_x - self.pixel_x) * 0.3
        self.pixel_y += (self.target_y - self.pixel_y) * 0.3
    
    def draw(self, screen, camera_x=0, camera_y=0):
        if not self.visible:
            return
            
        screen_x = self.pixel_x - camera_x
        screen_y = self.pixel_y - camera_y
        
        # Dibujar cursor (cuadrado con esquinas)
        rect = pygame.Rect(screen_x, screen_y, TILE_SIZE, TILE_SIZE)
        pygame.draw.rect(screen, (255, 255, 255), rect, 3)
        
        # Dibujar esquinas
        corner_length = 8
        corners = [
            (screen_x, screen_y, screen_x + corner_length, screen_y),  # Superior izquierda -
            (screen_x, screen_y, screen_x, screen_y + corner_length),  # Superior izquierda |
            (screen_x + TILE_SIZE, screen_y, screen_x + TILE_SIZE - corner_length, screen_y),  # Superior derecha -
            (screen_x + TILE_SIZE, screen_y, screen_x + TILE_SIZE, screen_y + corner_length),  # Superior derecha |
            (screen_x, screen_y + TILE_SIZE, screen_x + corner_length, screen_y + TILE_SIZE),  # Inferior izquierda -
            (screen_x, screen_y + TILE_SIZE, screen_x, screen_y + TILE_SIZE - corner_length),  # Inferior izquierda |
            (screen_x + TILE_SIZE, screen_y + TILE_SIZE, screen_x + TILE_SIZE - corner_length, screen_y + TILE_SIZE),  # Inferior derecha -
            (screen_x + TILE_SIZE, screen_y + TILE_SIZE, screen_x + TILE_SIZE, screen_y + TILE_SIZE - corner_length)  # Inferior derecha |
        ]
        
        for start_x, start_y, end_x, end_y in corners:
            pygame.draw.line(screen, (255, 255, 255), (start_x, start_y), (end_x, end_y), 3)