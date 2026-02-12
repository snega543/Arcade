from arcade import Window, set_background_color, color
from setting import SCREEN_WIDTH, SCREEN_HEIGHT
from views.views import MenuView


class ButtleCity(Window):
    def __init__(self, width, height):
        super().__init__(width, height)
        set_background_color(color.BLACK)

        self.main_menu = MenuView()
        self.show_view(self.main_menu)


if __name__ == "__main__":
    app = ButtleCity(SCREEN_WIDTH, SCREEN_HEIGHT)
    app.run()