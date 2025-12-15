import pygame
import sys
from config import *

class Game:
    def __init__(self):
        # Инициализация Pygame
        pygame.init()
        
        # Создание игрового окна
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(WINDOW_TITLE)
        
        # Частота кадров
        self.clock = pygame.time.Clock()
        self.running = True
    
    def run(self):
        """Основной игровой цикл"""
        while self.running:
            # Обработка событий
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
            
            # Заполнение экрана цветом фона
            self.screen.fill(BACKGROUND_COLOR)
            
            # Обновление экрана
            pygame.display.flip()
            
            # Ограничение FPS
            self.clock.tick(FPS)
        
        # Завершение работы Pygame
        pygame.quit()
        sys.exit()