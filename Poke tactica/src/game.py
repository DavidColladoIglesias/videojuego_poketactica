# src/game.py
import pygame
from src.estados.menu import MenuState
from settings import GameStates

class Game:
    def __init__(self, screen):
        self.screen = screen
        
        self.states = {
            GameStates.MENU: MenuState(self),
        }
        self.current_state = GameStates.MENU
        
    def change_state(self, new_state):
        if new_state in self.states:
            self.current_state = new_state
            if hasattr(self.states[new_state], 'reset'):
                self.states[new_state].reset()
        else:
            print(f"Estado {new_state} no implementado aún")
    
    def handle_event(self, event):
        if self.current_state in self.states:
            self.states[self.current_state].handle_event(event)
    
    def update(self, dt):
        if self.current_state in self.states:
            self.states[self.current_state].update(dt)
    
    def draw(self):
        if self.current_state in self.states:
            self.states[self.current_state].draw(self.screen)