import pygame

class userInterfaceState:
    def __init__(self):
        self.button = "spacebar"
        self.player_name = []
        self.player_level = 1

        self.level_titles = {
            1: "This is the name of Level One",
            2: "This is the name of Level Two",
            3: "This is the name of Level Three"
        }

        self.press_button_modes = {
            "walk": f"Press {self.button} to walk.",
            "run": f"Press {self.button} to run!",
            "switch": f"Press {self.button} to switch direction."
        }

        self.doubletap_button_modes = {
            "jump": "Double tap to jump.",
            "slide": "Double tap to slide"
        }

        self.press_button = self.press_button_modes["walk"]
        self.doubletap_button = self.doubletap_button_modes["jump"]


    def switch_press_button_mode(self, new_mode:str):
        """Reassign the explanatory text for pressing the button"""
        self.press_button = self.press_button_modes[new_mode]

    def switch_doubletap_button_mode(self, new_mode:str):
        """Reassign the explanatory text for doubletapping the button"""
        self.doubletap_button = self.doubletap_button_modes[new_mode]

    def switch_player_name(self, new_name:str):
        """Reassign the player name"""
        self.player_name = new_name

    def levelup(self):
        """Increase player level by one"""
        self.player_level += 1
        

class userInterfaceRender:
    def __init__(self, engine, state:userInterfaceState):
        self.engine = engine
        self.state = state
        self.font = pygame.font.Font(None, 64)
        self.small = pygame.font.Font(None, 32)

    def draw_welcome(self, surface:pygame.Surface):
        surface.fill((0, 0, 0))
        title = self.font.render(self.state.level_titles[1], True, (255,255,255))
        msg = self.small.render("Press SPACE to continue", True, (200,200,200))

        title_rect = title.get_rect(center=(self.engine.settings.WIDTH//2, self.engine.settings.HEIGHT//2 - 40))
        msg_rect = msg.get_rect(center=(self.engine.settings.WIDTH//2, self.engine.settings.HEIGHT//2 + 40))

        surface.blit(title, title_rect)
        surface.blit(msg, msg_rect)

