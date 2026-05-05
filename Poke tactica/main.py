
import pygame
import sys
from settings import SCREEN_WIDTH, SCREEN_HEIGHT, FPS
from src.game import Game

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Poké Táctica")
    clock = pygame.time.Clock()
    
    game = Game(screen)
    
    while True:
        dt = clock.tick(FPS) / 1000.0  # Delta time en segundos
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            game.handle_event(event)
        
        game.update(dt)
        game.draw()
        pygame.display.flip()

if __name__ == "__main__":
    main()