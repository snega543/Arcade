from arcade import Sprite
from setting import SPRITE_SCALING_TANK


class TankUser(Sprite):
    def __init__(self, x, y):
        super().__init__("./sprites/tank/tank_top.png", SPRITE_SCALING_TANK)
        self.center_x = x
        self.center_y = y
        self.life = 3