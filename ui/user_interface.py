import pygame

class userInterfaceState:
    def __init__(self):
        self.button = None
        self.player_name = []
        self.player_level = 1
        self.world_level = 1
        self.button_mode = "walk"

        self.level_titles = {
            1: "Level One: In the beginning, there was {button}.",
            2: "This is the name of Level Two",
            3: "This is the name of Level Three"
        }

        self.press_button_modes = {
            "walk": "Press {button} to walk.",
            "run": "Press {button} to run!",
            "switch": "Press {button} to switch direction.",
            "jump": "Press {button} to jump."
        }

        self.doubletap_button_modes = {
            "jump": "Double tap to jump.",
            "slide": "Double tap to slide"
        }

        self.level_goals = {
            1: 700,
            2: 1200,
            3: 700
        }

        self.level_modes = {
            1: "walk",
            2: "run",
            3: "walk"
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

    def reassign_button(self, new_button):
        self.button = new_button        

class userInterfaceRender:
    def __init__(self, engine, state:userInterfaceState):
        self.engine = engine
        self.state = state
        self.font = pygame.font.Font(None, 64)
        self.small = pygame.font.Font(None, 32)

    def draw_game_ended(self, surface:pygame.Surface):
        surface.fill((0, 0, 0))
        title = self.font.render("Game Complete. Yay.", True, (255,255,255))

        title_rect = title.get_rect(center=(self.engine.settings.WIDTH//2, self.engine.settings.HEIGHT//2 - 40))

        surface.blit(title, title_rect)

    def draw_welcome(self, surface:pygame.Surface):
        surface.fill((0, 0, 0))
        title = self.font.render("Prequel..", True, (255,255,255))
        msg = self.small.render("Press your desired action-button.", True, (200,200,200))

        title_rect = title.get_rect(center=(self.engine.settings.WIDTH//2, self.engine.settings.HEIGHT//2 - 40))
        msg_rect = msg.get_rect(center=(self.engine.settings.WIDTH//2, self.engine.settings.HEIGHT//2 + 40))

        surface.blit(title, title_rect)
        surface.blit(msg, msg_rect)

    def draw_settings(self, surface: pygame.Surface, hold_progress: float, selected_index: int):
        surface.fill((0, 0, 0))

        options = ["Continue", "New Game"]

        msg = self.small.render("Use your button to select action..", True, (200,200,200))
        msg_rect = msg.get_rect(center=(self.engine.settings.WIDTH//2, self.engine.settings.HEIGHT//3))
        surface.blit(msg, msg_rect)

        for i, text in enumerate(options):
            is_selected = (i == selected_index)

            color = (255, 255, 255) if is_selected else (150, 150, 150)
            label = self.small.render(text, True, color)

            x = self.engine.settings.WIDTH // 2
            y = self.engine.settings.HEIGHT // 2 + i * 40

            rect = label.get_rect(center=(x, y))
            surface.blit(label, rect)

            # Draw hold-fill effect only on selected option
            if is_selected and hold_progress > 0:
                fill_width = int(rect.width * hold_progress)

                fill_rect = pygame.Rect(
                    rect.left,
                    rect.top,
                    fill_width,
                    rect.height
                )

                overlay = pygame.Surface((fill_rect.width, fill_rect.height))
                overlay.set_alpha(120)
                overlay.fill((255, 255, 255))

                surface.blit(overlay, fill_rect)

    def draw_level_intro(self, surface:pygame.Surface, level:int, mode:str):

        surface.fill((0, 0, 0))

        title_text = self.state.level_titles[level].format(button=pygame.key.name(self.state.button))
        title = self.font.render(
            title_text, 
            True, 
            (255,255,255)
        )

        msg_text = self.state.press_button_modes[mode].format(button=pygame.key.name(self.state.button))
        msg = self.small.render(
            msg_text, 
            True, 
            (200,200,200)
        )

        title_rect = title.get_rect(
            center=(
                self.engine.settings.WIDTH//2, 
                self.engine.settings.HEIGHT//2 - 40
            )
        )

        msg_rect = msg.get_rect(
            center=(
                self.engine.settings.WIDTH//2, 
                self.engine.settings.HEIGHT//2 + 40
            )
        )

        surface.blit(title, title_rect)
        surface.blit(msg, msg_rect)

    def draw_level_actual(self, surface:pygame.Surface, level:int, mode:str):

        surface.fill((0, 0, 0))
        self.draw_player(surface, self.engine.player)

        goal_x = self.state.level_goals[level] - self.engine.camera_x

        pygame.draw.rect(
            surface,
            (255, 255, 255),
            pygame.Rect(goal_x, 400, 20, 20)
        )

    def draw_player(self, surface, player):
        camera_x = self.engine.camera_x

        pygame.draw.rect(
            surface,
            (255, 255, 255),
            pygame.Rect(
                player.x - camera_x,
                player.y,
                40,
                40
            )
        )

