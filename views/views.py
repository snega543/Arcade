from arcade import (View, set_background_color, color, SpriteList, PhysicsEngineSimple, Sprite,
                    check_for_collision_with_list)
from arcade.gui import UIManager, UILabel, UIFlatButton, UIAnchorLayout, UIBoxLayout
from actors.tank.tank import TankUser
from actors.enemy.enemy import Enemy
from setting import (SPRITE_SCALING_WALL, MOVEMENT_SPEED_TANK, MOVEMENT_SPEED_ENEMY_TANK_1, BULLET_COOLDOWN)
from actors.bullet.bullet import BulletPlyer, BulletEnemy
import arcade
import random


move_direction = [0, 90, 180, 270]


class Level(View):
    def __init__(self, enemy_level):
        super().__init__()

        self.enemy_level = enemy_level

        self.texture = [
            "./sprites/enemies/enemy_1.png",
            "./sprites/enemies/enemy_2.png",
            "./sprites/enemies/enemy_3.png",
        ]

        self.life_enemy = [1, 2, 3]

        set_background_color(color.BLACK)

        self.duration_enemy = 0
        self.enemies_1 = SpriteList()

        self.bullet_plyer = SpriteList()
        self.bullet_enemy = SpriteList()
        self.bullet_timer = 0

        self.tank_plyer = SpriteList()
        self.walls = SpriteList()
        self.tank_sprite = TankUser(400, 50)
        self.tank_plyer.append(self.tank_sprite)
        self.create_wall_and_enemies()
        self.physics_engine = PhysicsEngineSimple(self.tank_sprite, [self.walls, self.enemies_1])
        arcade.schedule(self.move_enemy, 2.5)
        arcade.schedule(self.winner_show_view, 3)

    def create_wall_and_enemies(self):
        for i in range(20, 800, 40):
            wall_buttom = Sprite("./sprites/wall/wall_1.png", SPRITE_SCALING_WALL)
            wall_top = Sprite("./sprites/wall/wall_1.png", SPRITE_SCALING_WALL)

            wall_buttom.center_x = i
            wall_buttom.center_y = 20

            wall_top.center_x = i
            wall_top.center_y = 780

            self.walls.append(wall_buttom)
            self.walls.append(wall_top)

        for i in range(20, 780, 40):
            wall_right = Sprite("./sprites/wall/wall_1.png", SPRITE_SCALING_WALL)
            wall_left = Sprite("./sprites/wall/wall_1.png", SPRITE_SCALING_WALL)

            wall_right.center_x = 780
            wall_right.center_y = i

            wall_left.center_x = 20
            wall_left.center_y = i

            self.walls.append(wall_right)
            self.walls.append(wall_left)

        for x in range(200, 600, 50):
            enemy = Enemy(x=x, y=400, path=self.texture[self.enemy_level], life=self.life_enemy[self.enemy_level])
            enemy.angle = move_direction[random.randint(0, 3)]
            if enemy.angle == 0:
                enemy.change_x = 0
                enemy.change_y = MOVEMENT_SPEED_ENEMY_TANK_1
            elif enemy.angle == 180:
                enemy.change_x = 0
                enemy.change_y = -MOVEMENT_SPEED_ENEMY_TANK_1
            elif enemy.angle == 270:
                enemy.change_y = 0
                enemy.change_x = -MOVEMENT_SPEED_ENEMY_TANK_1
            elif enemy.angle == 90:
                enemy.change_y = 0
                enemy.change_x = MOVEMENT_SPEED_ENEMY_TANK_1
            self.enemies_1.append(enemy)

    def on_draw(self) -> bool | None:
        self.clear()
        self.tank_plyer.draw()
        self.walls.draw()
        self.enemies_1.draw()
        self.bullet_plyer.draw()
        self.bullet_enemy.draw()

    def on_update(self, delta_time):
        self.physics_engine.update()
        self.enemies_1.update()
        self.bullet_timer += 1

        for enemy in self.enemies_1:
            hit_walls = check_for_collision_with_list(enemy, self.walls)

            if hit_walls:
                if enemy.angle == 0:
                    enemy.angle = 180
                    enemy.change_x = 0
                    enemy.change_y = -MOVEMENT_SPEED_ENEMY_TANK_1
                elif enemy.angle == 180:
                    enemy.angle = 0
                    enemy.change_x = 0
                    enemy.change_y = MOVEMENT_SPEED_ENEMY_TANK_1
                elif enemy.angle == 270:
                    enemy.angle = 90
                    enemy.change_y = 0
                    enemy.change_x = MOVEMENT_SPEED_ENEMY_TANK_1
                elif enemy.angle == 90:
                    enemy.angle = 270
                    enemy.change_y = 0
                    enemy.change_x = -MOVEMENT_SPEED_ENEMY_TANK_1

        if self.bullet_timer == BULLET_COOLDOWN:
            for enemy in self.enemies_1:
                self.shoot_enemy(enemy_x=enemy.center_x, enemy_y=enemy.center_y, enemy_angle=enemy.angle)

            self.bullet_timer = 0

        for bullet in self.bullet_plyer:
            bullet.update()

        for bullet in self.bullet_enemy:
            bullet.update()

        self.wall_and_enemy_hit()

    def shoot_plyer(self):
        self.bullet_plyer.append(BulletPlyer(
            x=self.tank_sprite.center_x,
            y=self.tank_sprite.center_y,
            angle_tank=self.tank_sprite.angle
        ))

    def shoot_enemy(self, enemy_x, enemy_y, enemy_angle):
        self.bullet_enemy.append(BulletEnemy(
            x=enemy_x,
            y=enemy_y,
            angle_tank=enemy_angle
        ))

    def winner_show_view(self, delta):
        if len(self.enemies_1) == 0 and len(self.bullet_enemy) == 0:
            arcade.unschedule(self.winner_show_view)
            arcade.unschedule(self.move_enemy)
            self.window.show_view(WinnerGameView())

    def wall_and_enemy_hit(self):
        for bullet in self.bullet_plyer:
            hit_wall = check_for_collision_with_list(bullet, self.walls)

            if hit_wall:
                self.bullet_plyer.remove(bullet)

        for bullet in self.bullet_enemy:
            hit_wall = check_for_collision_with_list(bullet, self.walls)

            if hit_wall:
                self.bullet_enemy.remove(bullet)

        for bullet in self.bullet_plyer:
            hit_enemy = check_for_collision_with_list(bullet, self.enemies_1)

            if hit_enemy:
                self.bullet_plyer.remove(bullet)
                for enemy in hit_enemy:
                    enemy.life -= 1
                    if enemy.life == 0:
                        self.enemies_1.remove(enemy)

        for bullet in self.bullet_enemy:
            hit_plyer = check_for_collision_with_list(bullet, self.tank_plyer)

            if hit_plyer:
                self.window.show_view(LooseGameView())


    def move_enemy(self, delta):
        self.duration_enemy = move_direction[random.randint(0, 3)]

        for enemy in self.enemies_1 :
            enemy.angle = self.duration_enemy
            if enemy.angle == 0:
                enemy.change_x = 0
                enemy.change_y = MOVEMENT_SPEED_ENEMY_TANK_1
            elif enemy.angle == 180:
                enemy.change_x = 0
                enemy.change_y = -MOVEMENT_SPEED_ENEMY_TANK_1
            elif enemy.angle == 270:
                enemy.change_y = 0
                enemy.change_x = -MOVEMENT_SPEED_ENEMY_TANK_1
            elif enemy.angle == 90:
                enemy.change_y = 0
                enemy.change_x = MOVEMENT_SPEED_ENEMY_TANK_1

    def on_key_press(self, key, modifiers):
        if key == arcade.key.UP:
            self.tank_sprite.change_y = MOVEMENT_SPEED_TANK
            self.tank_sprite.angle = 0
        elif key == arcade.key.DOWN:
            self.tank_sprite.change_y = -MOVEMENT_SPEED_TANK
            self.tank_sprite.angle = 180
        elif key == arcade.key.LEFT:
            self.tank_sprite.change_x = -MOVEMENT_SPEED_TANK
            self.tank_sprite.angle = 270
        elif key == arcade.key.RIGHT:
            self.tank_sprite.change_x = MOVEMENT_SPEED_TANK
            self.tank_sprite.angle = 90
        elif key == arcade.key.ESCAPE:
            self.window.show_view(StopGameView(self))
        elif key == arcade.key.SPACE:
            self.shoot_plyer()

    def on_key_release(self, key, modifiers):
        if key == arcade.key.UP or key == arcade.key.DOWN:
            self.tank_sprite.change_y = 0
        elif key == arcade.key.LEFT or key == arcade.key.RIGHT:
            self.tank_sprite.change_x = 0


class MenuView(View):
    def __init__(self):
        super().__init__()

        self.manager = UIManager()
        self.manager.enable()

        self.anchor = UIAnchorLayout()
        self.box_layout = UIBoxLayout(vertical=True, space_between=20)

        self.setup_widget()

        self.anchor.add(self.box_layout)
        self.manager.add(self.anchor)

    def on_draw(self) -> bool | None:
        self.clear()
        self.manager.draw()

    def setup_widget(self):
        label = UILabel(text="Buttle City", font_size=50, align="center")
        start_button = UIFlatButton(text="Начать игру", width=400, height=100)
        exit_button = UIFlatButton(text="Выход", width=400, height=100, style=UIFlatButton.STYLE_RED)

        exit_button.on_click = lambda event: self.exit_game()
        start_button.on_click = lambda event: self.start_game()

        self.box_layout.add(label)
        self.box_layout.add(start_button)
        self.box_layout.add(exit_button)

    def exit_game(self):
        self.window.close()

    def start_game(self):
        self.window.show_view(MenuChooseLevel())


class StopGameView(View):
    def __init__(self, level):
        super().__init__()

        self.level = level

        self.manager = UIManager()
        self.manager.enable()

        self.anchor = UIAnchorLayout()
        self.box_layout = UIBoxLayout(vertical=True, space_between=20)

        self.setup_widget()

        self.anchor.add(self.box_layout)
        self.manager.add(self.anchor)

    def setup_widget(self):
        title = UILabel(text="Пауза", font_size=50, align="center")
        continue_button = UIFlatButton(text="Продолжить", width=400, height=100)
        back_menu_button = UIFlatButton(text="Выход в меню", width=400, height=100, style=UIFlatButton.STYLE_RED)

        continue_button.on_click = lambda event: self.continue_game()
        back_menu_button.on_click = lambda event: self.back_menu()

        self.box_layout.add(title)
        self.box_layout.add(continue_button)
        self.box_layout.add(back_menu_button)

    def on_draw(self) -> bool | None:
        self.clear()
        self.manager.draw()

    def continue_game(self):
        self.window.show_view(self.level)

    def back_menu(self):
        self.window.show_view(MenuView())


class MenuChooseLevel(View):
    def __init__(self):
        super().__init__()

        self.manager = UIManager()
        self.manager.enable()

        self.anchor = UIAnchorLayout()
        self.box_layout = UIBoxLayout(vertical=True, space_between=20)

        self.setup_widget()

        self.anchor.add(self.box_layout)
        self.manager.add(self.anchor)

    def setup_widget(self):
        title = UILabel(text="Выбор уровня", font_size=20, align="center")
        self.box_layout.add(title)

        level1_button = UIFlatButton(text=f"Уровень 1", width=400, height=100)
        level1_button.on_click = lambda event: self.window.show_view(Level(enemy_level=0))
        self.box_layout.add(level1_button)

        level2_button = UIFlatButton(text=f"Уровень 2", width=400, height=100)
        level2_button.on_click = lambda event: self.window.show_view(Level(enemy_level=1))
        self.box_layout.add(level2_button)

        level3_button = UIFlatButton(text=f"Уровень 3", width=400, height=100)
        level3_button.on_click = lambda event: self.window.show_view(Level(enemy_level=2))
        self.box_layout.add(level3_button)

        back_menu_button = UIFlatButton(text="Назад в меню", width=400, height=100, style=UIFlatButton.STYLE_RED)
        back_menu_button.on_click = lambda event: self.window.show_view(MenuView())
        self.box_layout.add(back_menu_button)

    def on_draw(self) -> bool | None:
        self.clear()
        self.manager.draw()


class LooseGameView(View):
    def __init__(self):
        super().__init__()

        self.manager = UIManager()
        self.manager.enable()

        self.anchor = UIAnchorLayout()
        self.box_layout = UIBoxLayout(vertical=True, space_between=20)

        self.setup_widget()

        self.anchor.add(self.box_layout)
        self.manager.add(self.anchor)

    def setup_widget(self):
        title = UILabel(text="Проигрышь!!!", text_color=arcade.color.RED, font_size=20, align="center")
        self.box_layout.add(title)

        back_menu_button = UIFlatButton(text="Назад в меню", width=400, height=100, style=UIFlatButton.STYLE_RED)
        back_menu_button.on_click = lambda event: self.window.show_view(MenuChooseLevel())

        self.box_layout.add(back_menu_button)

    def on_draw(self) -> bool | None:
        self.clear()
        self.manager.draw()


class WinnerGameView(View):
    def __init__(self):
        super().__init__()

        self.manager = UIManager()
        self.manager.enable()

        self.anchor = UIAnchorLayout()
        self.box_layout = UIBoxLayout(vertical=True, space_between=20)

        self.setup_widget()

        self.anchor.add(self.box_layout)
        self.manager.add(self.anchor)

    def setup_widget(self):
        title = UILabel(text="Уровень пройден!!!", text_color=arcade.color.GREEN, font_size=20, align="center")
        self.box_layout.add(title)

        back_menu_button = UIFlatButton(text="Назад в меню", width=400, height=100, style=UIFlatButton.STYLE_RED)
        back_menu_button.on_click = lambda event: self.window.show_view(MenuChooseLevel())

        self.box_layout.add(back_menu_button)

    def on_draw(self) -> bool | None:
        self.clear()
        self.manager.draw()