from setting import BULLET_SPEED, BULLET_SCALING
from arcade import Sprite


class BulletPlyer(Sprite):
    def __init__(self, x, y, angle_tank):
        super().__init__("./sprites/bullet/bullet_plyer.png", BULLET_SCALING)
        self.center_x = x
        self.center_y = y
        self.angle_tank = angle_tank
        self.speed = BULLET_SPEED

    def update(self):
        if self.angle_tank == 0:
            self.center_y += self.speed
        elif self.angle_tank == 180:
            self.center_y -= self.speed
        elif self.angle_tank == 270:
            self.center_x -= self.speed
        elif self.angle_tank == 90:
            self.center_x += self.speed


class BulletEnemy(Sprite):
    def __init__(self, x, y, angle_tank):
        super().__init__("./sprites/bullet/bullet_enemy.png", BULLET_SCALING)
        self.center_x = x
        self.center_y = y
        self.angle_tank = angle_tank
        self.speed = BULLET_SPEED

    def update(self):
        if self.angle_tank == 0:
            self.center_y += self.speed
        elif self.angle_tank == 180:
            self.center_y -= self.speed
        elif self.angle_tank == 270:
            self.center_x -= self.speed
        elif self.angle_tank == 90:
            self.center_x += self.speed