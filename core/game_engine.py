import pygame
from settings import gameSettings
from ui.user_interface import userInterfaceState, userInterfaceRender

class gameEngine:
    def __init__(self, settings:gameSettings):

        pygame.init()
        pygame.mixer.init()

        self.settings = settings
        self.screen = pygame.display.set_mode((settings.WIDTH, settings.HEIGHT))
        pygame.display.set_caption(settings.screen_title)

        self.clock = pygame.time.Clock()
        self.dt = 0

        self.ui_state = userInterfaceState()
        self.ui_render = userInterfaceRender(self, self.ui_state)

        self.running = True
        self.showing_welcome = True

        self.run()

        if settings.debug_mode:
            print("Game engine initialized.")

    def change_level(self, new_level):
        self.level = new_level

    def run(self):
        while self.running:

            # Pump events
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

                if self.showing_welcome and event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        self.showing_welcome = False     # exit welcome screen later

            # DRAW SCREEN
            if self.showing_welcome:
                self.ui_render.draw_welcome(self.screen)
            else:
                self.screen.fill((30, 30, 30))   # Placeholder for actual game later

            pygame.display.flip()

            # FRAME LIMIT
            self.dt = self.clock.tick(60) / 1000.0