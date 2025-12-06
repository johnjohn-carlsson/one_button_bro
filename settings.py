SCREEN_SIZE = [600,600]


class gameSettings:
    def __init__(self):
        self.screen_x_axis = SCREEN_SIZE[0]
        self.screen_y_axis = SCREEN_SIZE[1]

        print("Screen size set to:")
        print("X-Axis:",self.screen_x_axis)
        print("Y-Axis:",self.screen_y_axis)