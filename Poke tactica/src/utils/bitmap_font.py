# src/utils/bitmap_font.py
import pygame

class BitmapFont:
    """Clase para manejar fuentes bitmap desde sprite sheet"""
    
    def __init__(self, font_image_path, char_width, char_height, chars_order):
        self.sprite_sheet = pygame.image.load(font_image_path).convert_alpha()
        self.char_width = char_width
        self.char_height = char_height
        self.chars_order = chars_order
        
        sheet_width = self.sprite_sheet.get_width()
        sheet_height = self.sprite_sheet.get_height()
        
        self.chars_per_row = sheet_width // char_width
        
        print(f"Bitmap Font cargado: {sheet_width}x{sheet_height}")
        print(f"  - Tamano de caracter: {char_width}x{char_height}")
        print(f"  - Caracteres por fila: {self.chars_per_row}")
        
        self.char_map = {}
        for i, char in enumerate(chars_order):
            row = i // self.chars_per_row
            col = i % self.chars_per_row
            
            x = col * char_width
            y = row * char_height
            
            if x + char_width <= sheet_width and y + char_height <= sheet_height:
                self.char_map[char] = self.sprite_sheet.subsurface((x, y, char_width, char_height))
        
        print(f"  - {len(self.char_map)} caracteres cargados correctamente")
        
        self.default_char = self.char_map.get('?', list(self.char_map.values())[0] if self.char_map else None)
    
    def render(self, text, color=(255, 255, 255), scale=1):
        if not text or not self.char_map:
            return pygame.Surface((0, 0))
        
        text = text.upper()
        total_width = len(text) * self.char_width * scale
        total_height = self.char_height * scale
        
        text_surface = pygame.Surface((total_width, total_height), pygame.SRCALPHA)
        
        for i, char in enumerate(text):
            char_surface = self.char_map.get(char, self.default_char)
            
            if char_surface:
                char_surface = char_surface.copy()
                color_surface = pygame.Surface(char_surface.get_size(), pygame.SRCALPHA)
                color_surface.fill(color)
                char_surface.blit(color_surface, (0, 0), special_flags=pygame.BLEND_MULT)
                
                if scale != 1:
                    new_size = (int(char_surface.get_width() * scale), 
                               int(char_surface.get_height() * scale))
                    char_surface = pygame.transform.smoothscale(char_surface, new_size)
                
                x_pos = i * self.char_width * scale
                text_surface.blit(char_surface, (x_pos, 0))
        
        return text_surface
    
    def get_text_width(self, text, scale=1):
        return len(text) * self.char_width * scale
    
    def get_text_height(self, scale=1):
        return self.char_height * scale