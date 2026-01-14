SCREEN_SIZE = [1000,600]
WINDOW_TITLE = "One Button Hero"

class gameSettings:
    def __init__(self, debug_mode:bool):
        self.debug_mode = debug_mode
        self.WIDTH = SCREEN_SIZE[0]
        self.HEIGHT = SCREEN_SIZE[1]
        self.screen_title = WINDOW_TITLE

        if self.debug_mode:
            print("Screen size set to:")
            print("X-Axis:",self.WIDTH)
            print("Y-Axis:",self.HEIGHT)

    def get_screensize(self) -> tuple:
        """Returns a tuple of the screen size as (X,Y)"""
        return (self.WIDTH,self.HEIGHT)