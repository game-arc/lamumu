import pygame as pg
from settings import *
import sys, os

class ObjectRenderer:
    def __init__(self, game):
        self.game = game
        self.screen = game.screen
        self.wall_textures = self.load_wall_textures()
        self.sky_image = self.get_texture('resources/textures/sky.png', (WIDTH, HALF_HEIGHT))
        self.sky_offset = 0
        self.blood_screen = self.get_texture('resources/textures/blood_screen.png', RES)
        self.digit_size = 90
        self.digit_images = [self.get_texture(f'resources/textures/digits/{i}.png', [self.digit_size] * 2)
                            for i in range(11)]
        self.digits = dict(zip(map(str, range(11)), self.digit_images))
        self.game_over_image = self.get_texture('resources/textures/game_over.png', RES)
        try:
            self.win_image = self.get_texture('resources/textures/you_win.png', RES)
            print("YOU WIN image loaded successfully")
        except FileNotFoundError:
            print("YOU WIN image not found at resources/textures/you_win.png")
            self.win_image = None  # Fallback to text if image is missing
            self.font = pg.font.Font(None, 100)  # Default font, size 100

    def draw(self):
        self.draw_background()
        self.render_game_objects()
        self.draw_player_health()
        # Ensure win screen is drawn on top and persists
        if hasattr(self.game, 'win_trigger') and self.game.win_trigger:
            self.draw_win()

    def game_over(self):
        self.screen.blit(self.game_over_image, (0, 0))

    def draw_player_health(self):
        health = str(max(0, self.game.player.health))
        for i, char in enumerate(health):
            self.screen.blit(self.digits[char], (i * self.digit_size, 0))
        self.screen.blit(self.digits['10'], ((i + 1) * self.digit_size, 0))

    def player_damage(self):
        self.screen.blit(self.blood_screen, (0, 0))

    def draw_background(self):
        self.sky_offset = (self.sky_offset + 4.0 * self.game.player.rel) % WIDTH
        self.screen.blit(self.sky_image, (-self.sky_offset, 0))
        self.screen.blit(self.sky_image, (-self.sky_offset + WIDTH, 0))
        pg.draw.rect(self.screen, FLOOR_COLOR, (0, HALF_HEIGHT, WIDTH, HEIGHT))

    def render_game_objects(self):
        list_objects = sorted(self.game.raycasting.objects_to_render, key=lambda t: t[0], reverse=True)
        for depth, image, pos in list_objects:
            self.screen.blit(image, pos)

    def draw_win(self):
        if self.win_image:
            self.screen.blit(self.win_image, (0, 0))
        else:
            win_text = self.font.render("YOU WIN", True, (255, 255, 255))  # White text
            text_rect = win_text.get_rect(center=(HALF_WIDTH, HALF_HEIGHT))
            self.screen.blit(win_text, text_rect)

    @staticmethod
    # def get_texture(path, res=(TEXTURE_SIZE, TEXTURE_SIZE)):
    #     texture = pg.image.load(path).convert_alpha()
    #     return pg.transform.scale(texture, res)
    def get_texture(path, res=(TEXTURE_SIZE, TEXTURE_SIZE)):
        if getattr(sys, 'frozen', False):  # Running as executable
            base_path = sys._MEIPASS
        else:  # Running as script
            base_path = os.path.dirname(__file__)
        full_path = os.path.join(base_path, path)
        texture = pg.image.load(full_path).convert_alpha()
        return pg.transform.scale(texture, res)

    def load_wall_textures(self):
        return {
            1: self.get_texture('resources/textures/1.png'),
            2: self.get_texture('resources/textures/2.png'),
            3: self.get_texture('resources/textures/3.png'),
            4: self.get_texture('resources/textures/4.png'),
            5: self.get_texture('resources/textures/5.png'),
        }