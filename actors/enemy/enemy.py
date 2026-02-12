from arcade import Sprite
from setting import SPRITE_SCALING_ENEMY


class Enemy(Sprite):
    def __init__(self, x, y, path, life):
        super().__init__(path, SPRITE_SCALING_ENEMY)
        self.center_x = x
        self.center_y = y
        self.life = life
