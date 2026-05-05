# src/estados/estado.py
class Estado:
    """Clase base para todos los estados del juego"""
    
    def __init__(self, game):
        self.game = game
        
    def handle_event(self, event):
        """Maneja eventos de entrada"""
        pass
        
    def update(self, dt):
        """Actualiza la lógica del estado"""
        pass
        
    def draw(self, screen):
        """Dibuja en la pantalla"""
        pass
        
    def reset(self):
        """Reinicia el estado cuando se entra en él"""
        pass