# src/estados/menu.py
import pygame
import os
import random  # Añadido para colores aleatorios
from src.estados.estado import Estado
from settings import SCREEN_WIDTH, SCREEN_HEIGHT, GameStates

class MenuState(Estado):
    def __init__(self, game):
        # Configurar mixer con buffer pequeño para menor latencia
        pygame.mixer.pre_init(frequency=22050, size=-16, channels=2, buffer=256)
        pygame.mixer.init()
        
        super().__init__(game)
        
        # Obtener la ruta base del proyecto (directorio raíz)
        self.base_path = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        
        # Configurar rutas de assets
        self.assets_path = os.path.join(self.base_path, "assets")
        self.fonts_path = os.path.join(self.assets_path, "fonts")
        self.images_path = os.path.join(self.assets_path, "images")
        self.ui_path = os.path.join(self.images_path, "ui")
        self.sounds_path = os.path.join(self.assets_path, "sounds")
        self.sfx_path = os.path.join(self.sounds_path, "sfx")
        self.music_path = os.path.join(self.sounds_path, "music")
        
        # Cargar fuentes
        font_file = "EarlsRevenge.ttf"
        font_path = os.path.join(self.fonts_path, font_file)
        
        if os.path.exists(font_path):
            self.font = pygame.font.Font(font_path, 74)
            self.small_font = pygame.font.Font(font_path, 36)
            print(f"Fuente cargada correctamente: {font_path}")
        else:
            print(f"Fuente no encontrada en: {font_path}")
            # Fallback a fuente por defecto
            self.font = pygame.font.Font(None, 74)
            self.small_font = pygame.font.Font(None, 36)
        
        self.options = ['Jugar', 'Cargar', 'Opciones', 'Salir']
        self.selected = 0
        
        # Variables para el color aleatorio con delay
        self.ultimo_cambio_color = 0
        self.delay_color = 200  # 500 milisegundos = 0.5 segundos
        self.color_seleccionado = (255, 255, 0)  # Color inicial (amarillo)
        
        # Cargar imagen del título
        title_path = os.path.join(self.ui_path, "titulofinal.png")
        try:
            self.title_image = pygame.image.load(title_path).convert_alpha()
            print(f"Imagen del título cargada correctamente: {title_path}")
        except Exception as e:
            self.title_image = None
            print(f"Imagen del título no encontrada en {title_path}: {e}")
        
        # GIF ANIMADO DE FONDO
        self.frames_fondo = None
        self.indice_frame = 0
        self.tiempo_ultimo_frame = 0
        
        gif_path = os.path.join(self.ui_path, "fondo_menu.gif")
        try:
            if os.path.exists(gif_path):
                if hasattr(pygame.image, 'load_animation'):
                    self.frames_fondo = pygame.image.load_animation(gif_path)
                    print(f"GIF cargado correctamente con {len(self.frames_fondo)} frames")
                else:
                    print("Usando Pygame estándar - Cargando frames manualmente")
                    self.frames_fondo = self.cargar_gif_manual(gif_path)
            else:
                print(f"Archivo GIF no encontrado en: {gif_path}")
        except Exception as e:
            self.frames_fondo = None
            print(f"Error cargando GIF de fondo: {e}")
        
        # Cargar imagen del cursor/dedo
        cursor_path = os.path.join(self.ui_path, "cursor.png")
        try:
            self.cursor_image = pygame.image.load(cursor_path).convert_alpha()
            self.cursor_image = pygame.transform.smoothscale(self.cursor_image, (40, 40))
            print(f"Imagen del dedo cargada correctamente: {cursor_path}")
        except Exception as e:
            self.cursor_image = None
            print(f"Imagen del dedo no encontrada en {cursor_path}: {e}")
        
        # Cargar el sonido del cursor - USANDO WAV 
        self.cursor_sound = None
        sound_path_wav = os.path.join(self.sfx_path, "cursor.wav")
        try:
            if os.path.exists(sound_path_wav):
                self.cursor_sound = pygame.mixer.Sound(sound_path_wav)
                self.cursor_sound.set_volume(0.5)
                print(f"Sonido del cursor cargado (WAV): {sound_path_wav}")
            else:
                print(f"Archivo de sonido no encontrado en: {sound_path_wav}")
        except Exception as e:
            print(f"Error cargando sonido del cursor: {e}")
        
        # Cargar música de fondo
        music_file = "Fire Emblem Theme.mp3"
        music_path_full = os.path.join(self.music_path, music_file)
        try:
            if os.path.exists(music_path_full):
                pygame.mixer.music.load(music_path_full)
                pygame.mixer.music.play(-1)
                pygame.mixer.music.set_volume(0.3)
                print(f"Música cargada: {music_path_full}")
            else:
                print(f"Archivo de música no encontrado en: {music_path_full}")
        except Exception as e:
            print(f"Error cargando música: {e}")
        
        # Ocultar el cursor del sistema
        pygame.mouse.set_visible(False)
    
    def cargar_gif_manual(self, ruta_gif):
        """
        Método alternativo para cargar GIF en pygame estándar
        """
        frames = []
        try:
            from PIL import Image
            gif = Image.open(ruta_gif)
            
            try:
                while True:
                    frame_rgba = gif.convert("RGBA")
                    frame_bytes = frame_rgba.tobytes()
                    frame_surface = pygame.image.fromstring(
                        frame_bytes, frame_rgba.size, "RGBA"
                    )
                    frames.append((frame_surface, 100))
                    gif.seek(gif.tell() + 1)
            except EOFError:
                pass
            
            print(f"GIF cargado manualmente con {len(frames)} frames")
            return frames
        except ImportError:
            print("PIL no instalado. No se puede cargar el GIF.")
            return None
        except Exception as e:
            print(f"Error cargando GIF manualmente: {e}")
            return None
    
    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            old_selected = self.selected
            
            if event.key == pygame.K_UP:
                self.selected = (self.selected - 1) % len(self.options)
            elif event.key == pygame.K_DOWN:
                self.selected = (self.selected + 1) % len(self.options)
            elif event.key == pygame.K_RETURN:
                if self.selected == 0:
                    print("Jugar")
                    # Aquí iría la lógica para cambiar al estado de juego
                elif self.selected == 1:
                    print("Cargar Partida")
                elif self.selected == 2:
                    print("Opciones")
                elif self.selected == 3:
                    pygame.quit()
                    exit()
            
            # Reproducir sonido si cambió la selección
            if old_selected != self.selected and self.cursor_sound:
                self.cursor_sound.play()
    
    def draw(self, screen):
        # DIBUJAR FONDO ANIMADO (GIF)
        if self.frames_fondo:
            ahora = pygame.time.get_ticks()
            
            frame_actual, delay = self.frames_fondo[self.indice_frame]
            
            if ahora - self.tiempo_ultimo_frame > delay:
                self.indice_frame = (self.indice_frame + 1) % len(self.frames_fondo)
                self.tiempo_ultimo_frame = ahora
            
            frame_escalado = pygame.transform.scale(frame_actual, (SCREEN_WIDTH, SCREEN_HEIGHT))
            screen.blit(frame_escalado, (0, 0))
        else:
            screen.fill((100, 150, 0))
        
        # Dibujar título
        if self.title_image:
            width_original, height_original = self.title_image.get_size()
            title_scale = 0.77
            new_width = int(width_original * title_scale)
            new_height = int(height_original * title_scale)
            new_title_size = pygame.transform.smoothscale(self.title_image, (new_width, new_height))
            title_rect = new_title_size.get_rect(center=(SCREEN_WIDTH//2, 250))
            screen.blit(new_title_size, title_rect)
        else:
            texto_respaldo = self.font.render("MI JUEGO", True, (255, 255, 255))
            text_rect = texto_respaldo.get_rect(center=(SCREEN_WIDTH//2, 250))
            screen.blit(texto_respaldo, text_rect)
        
        # Crear lista para guardar los textos
        opciones_textos = []
        for i, option in enumerate(self.options):
            color = (255, 255, 255) if i == self.selected else (128, 128, 128)
            text = self.small_font.render(option, True, color)
            text_rect = text.get_rect(center=(SCREEN_WIDTH//2, 420 + i * 50))
            opciones_textos.append((text, text_rect, i == self.selected))
        
        # Calcular y dibujar el CUADRO que envuelve todas las opciones
        if opciones_textos:
            primer_rect = opciones_textos[0][1]
            ultimo_rect = opciones_textos[-1][1]
    
            padding = 60
            cuadro_x = primer_rect.left - padding
            cuadro_y = primer_rect.top - padding
            cuadro_width = primer_rect.width + padding * 2
            cuadro_height = (ultimo_rect.bottom - primer_rect.top) + padding * 2
    
            # FONDO SEMITRANSPARENTE DENTRO DEL RECUADRO
            fondo_cuadro = pygame.Surface((cuadro_width, cuadro_height), pygame.SRCALPHA)
            fondo_cuadro.fill((0, 0, 0, 100))  # Negro con 100 de transparencia (0-255)
            screen.blit(fondo_cuadro, (cuadro_x, cuadro_y))
            
            # MARCO DECORATIVO (negro-blanco-negro)
            pygame.draw.rect(screen, (0, 0, 0), (cuadro_x - 3, cuadro_y - 3, cuadro_width + 6, cuadro_height + 6), 4)
            pygame.draw.rect(screen, (255, 255, 255), (cuadro_x - 2, cuadro_y - 2, cuadro_width + 4, cuadro_height + 4), 3)
            pygame.draw.rect(screen, (0, 0, 0), (cuadro_x - 1, cuadro_y - 1, cuadro_width + 2, cuadro_height + 2), 2)
    
        # Dibujar todos los textos y el cursor/dedo
        for text, text_rect, es_seleccionado in opciones_textos:
            
            # DIBUJAR EL DEDO
            if es_seleccionado and self.cursor_image:
                width_original,height_original= self.cursor_image.get_size()
                cursor_size=2
                new_width= int(width_original*cursor_size)
                new_height= int(height_original*cursor_size)
                new_cursor_size = pygame.transform.smoothscale(self.cursor_image,(new_width,new_height))
                
                cursor_x = text_rect.left - new_cursor_size.get_width() + 10
                cursor_y = text_rect.centery - new_cursor_size.get_height() // 2
                screen.blit(new_cursor_size, (cursor_x, cursor_y))
            
            # Rectángulo para la opción seleccionada CON COLOR ALEATORIO CON DELAY
            if es_seleccionado:
                # Cambiar color aleatorio cada 'delay_color' milisegundos
                ahora = pygame.time.get_ticks()
                if ahora - self.ultimo_cambio_color > self.delay_color:
                    self.color_seleccionado = (
                        random.randint(1, 255),
                        random.randint(1, 255), 
                        random.randint(1, 255)
                    )
                    self.ultimo_cambio_color = ahora
                
                padding_sel = 20
                rect_width = text_rect.width + padding_sel * 2
                rect_height = text_rect.height + padding_sel
                rect_x = text_rect.centerx - rect_width // 2
                rect_y = text_rect.centery - rect_height // 2
                
                rect_surface = pygame.Surface((rect_width, rect_height), pygame.SRCALPHA)
                rect_surface.fill((255, 255, 0, 30))
                screen.blit(rect_surface, (rect_x, rect_y))
                
                # Dibujar borde con color aleatorio (con delay)
                pygame.draw.rect(screen, self.color_seleccionado, (rect_x, rect_y, rect_width, rect_height), 3)
            
            # Dibujar el texto
            screen.blit(text, text_rect)