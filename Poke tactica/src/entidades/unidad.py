
import pygame
from settings import TILE_SIZE

class Unit:
    def __init__(self, x, y, unit_type, team):
        self.grid_x = x
        self.grid_y = y
        self.pixel_x = x * TILE_SIZE
        self.pixel_y = y * TILE_SIZE
        self.unit_type = unit_type
        self.team = team  # 'player' o 'enemy'
        
        # Stats básicos
        self.hp = 20
        self.max_hp = 20
        self.strength = 5
        self.magic = 3
        self.skill = 4
        self.speed = 5
        self.luck = 2
        self.defense = 4
        self.resistance = 3
        self.movement = 5
        
        # Estado
        self.selected = False
        self.moved = False
        self.acted = False
        self.alive = True
        
        # Animación
        self.animation_frame = 0
        self.animation_speed = 0.1
        
    def can_move_to(self, x, y, terrain_data):
        """Verifica si puede moverse a una posición"""
        distance = abs(self.grid_x - x) + abs(self.grid_y - y)
        return distance <= self.movement and not self.moved
    
    def take_damage(self, damage):
        self.hp -= damage
        if self.hp <= 0:
            self.hp = 0
            self.alive = False
    
    def update(self, dt):
        # Actualizar animaciones
        self.animation_frame += self.animation_speed
    
    def draw(self, screen, camera_x=0, camera_y=0):
        if not self.alive:
            return
            
        # Calcular posición en pantalla
        screen_x = self.pixel_x - camera_x
        screen_y = self.pixel_y - camera_y
        
        # Dibujar sprite (placeholder - rectángulo)
        color = (0, 255, 0) if self.team == 'player' else (255, 0, 0)
        if self.selected:
            color = (255, 255, 0)
            
        rect = pygame.Rect(screen_x, screen_y, TILE_SIZE, TILE_SIZE)
        pygame.draw.rect(screen, color, rect)
        pygame.draw.rect(screen, (255, 255, 255), rect, 2)
        
        # Dibujar barra de HP
        hp_width = (self.hp / self.max_hp) * TILE_SIZE
        hp_rect = pygame.Rect(screen_x, screen_y - 5, hp_width, 3)
        pygame.draw.rect(screen, (255, 0, 0), hp_rect)