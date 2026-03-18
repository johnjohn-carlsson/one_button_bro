import pygame
from settings import GROUND_Y, PLAYER_SIZE, GOAL_SIZE


class userInterfaceState:
    def __init__(self):
        self.button = None
        self.button_mode = "walk"

        self.level_titles = {
            1: "Level One: In the beginning, there was {button}.",
            2: "Level Two: Faster. Bolder. Still just {button}.",
            3: "Level Three: Funny, you don't look like you're going the right way.",
            4: "Level Four: Gravity is a suggestion. {button} disagrees.",
            5: "Level Five: One last run. Make it count.",
        }

        self.level_subtitles = {
            1: "A hero is born. Slowly. One step at a time.",
            2: "Speed is just commitment with better shoes.",
            3: "You've been going the wrong way this whole time.",
            4: "The ground is optional.",
            5: "Everything that has a beginning has an end. Almost.",
        }

        self.press_button_modes = {
            "walk":   "Hold {button} to walk.",
            "run":    "Hold {button} to run — don't let go.",
            "switch": "Press {button} to turn around. Then hold to walk.",
            "jump":   "Press {button} to jump. You'll figure out the rest.",
        }

        self.level_goals = {
            1: 700,
            2: 1400,
            3: 900,
            4: 1100,
            5: 2000,
        }

        self.level_modes = {
            1: "walk",
            2: "run",
            3: "switch",
            4: "jump",
            5: "run",
        }

        self.level_spawn_directions = {
            1: 1,
            2: 1,
            3: -1,
            4: 1,
            5: 1,
        }

    def reassign_button(self, new_button):
        self.button = new_button


class userInterfaceRender:
    def __init__(self, engine, state: userInterfaceState):
        self.engine = engine
        self.state = state
        self.font = pygame.font.Font(None, 40)
        self.small = pygame.font.Font(None, 32)

    def draw_game_ended(self, surface: pygame.Surface):
        surface.fill((0, 0, 0))
        btn_name = pygame.key.name(self.state.button)
        title = self.font.render(f"You did it. {btn_name} is proud.", True, (255, 255, 255))
        title_rect = title.get_rect(center=(self.engine.settings.WIDTH // 2, self.engine.settings.HEIGHT // 2 - 40))
        surface.blit(title, title_rect)

    def draw_welcome(self, surface: pygame.Surface):
        surface.fill((0, 0, 0))
        title = self.font.render("Prequel..", True, (255, 255, 255))
        msg = self.small.render("Press your desired action-button.", True, (200, 200, 200))

        title_rect = title.get_rect(center=(self.engine.settings.WIDTH // 2, self.engine.settings.HEIGHT // 2 - 40))
        msg_rect = msg.get_rect(center=(self.engine.settings.WIDTH // 2, self.engine.settings.HEIGHT // 2 + 40))

        surface.blit(title, title_rect)
        surface.blit(msg, msg_rect)

    def draw_settings(self, surface: pygame.Surface, hold_progress: float, selected_index: int):
        surface.fill((0, 0, 0))

        options = ["Continue", "New Game"]

        msg = self.small.render("Use your button to select action..", True, (200, 200, 200))
        msg_rect = msg.get_rect(center=(self.engine.settings.WIDTH // 2, self.engine.settings.HEIGHT // 3))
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

                fill_rect = pygame.Rect(rect.left, rect.top, fill_width, rect.height)

                overlay = pygame.Surface((fill_rect.width, fill_rect.height))
                overlay.set_alpha(120)
                overlay.fill((255, 255, 255))

                surface.blit(overlay, fill_rect)

    def draw_level_intro(self, surface: pygame.Surface, level: int, mode: str):
        surface.fill((0, 0, 0))

        btn = pygame.key.name(self.state.button)

        title_text = self.state.level_titles[level].format(button=btn)
        title = self.font.render(title_text, True, (255, 255, 255))

        msg_text = self.state.press_button_modes[mode].format(button=btn)
        msg = self.small.render(msg_text, True, (200, 200, 200))

        subtitle_text = self.state.level_subtitles[level]
        subtitle = self.small.render(subtitle_text, True, (150, 150, 150))

        cx = self.engine.settings.WIDTH // 2
        cy = self.engine.settings.HEIGHT // 2

        surface.blit(title, title.get_rect(center=(cx, cy - 60)))
        surface.blit(msg, msg.get_rect(center=(cx, cy + 10)))
        surface.blit(subtitle, subtitle.get_rect(center=(cx, cy + 50)))

    def draw_level_actual(self, surface: pygame.Surface, level: int, mode: str):
        W = self.engine.settings.WIDTH

        surface.fill((0, 0, 0))

        # Ground line
        pygame.draw.line(surface, (80, 80, 80), (0, GROUND_Y), (W, GROUND_Y), 2)

        self.draw_player(surface, self.engine.player)
        self.draw_goal(surface, level)
        self.draw_hud(surface, level, mode)

    def draw_goal(self, surface: pygame.Surface, level: int):
        goal_world_x = self.state.level_goals[level]
        goal_x = goal_world_x - self.engine.camera_x

        # Pole
        pygame.draw.line(surface, (200, 200, 200), (goal_x, GROUND_Y), (goal_x, GROUND_Y - 60), 2)

        # Flag triangle
        flag_points = [
            (goal_x, GROUND_Y - 60),
            (goal_x, GROUND_Y - 40),
            (goal_x + 20, GROUND_Y - 50),
        ]
        pygame.draw.polygon(surface, (255, 200, 0), flag_points)

    def draw_player(self, surface: pygame.Surface, player):
        camera_x = self.engine.camera_x
        sx = int(player.x - camera_x)
        sy = int(player.y - PLAYER_SIZE)  # bottom of rect sits on GROUND_Y

        # Body
        pygame.draw.rect(surface, (80, 160, 255), pygame.Rect(sx, sy, PLAYER_SIZE, PLAYER_SIZE))

        # Direction arrow
        if player.direction == 1:
            arrow = [
                (sx + PLAYER_SIZE,      sy + 10),
                (sx + PLAYER_SIZE,      sy + 30),
                (sx + PLAYER_SIZE + 10, sy + 20),
            ]
        else:
            arrow = [
                (sx,      sy + 10),
                (sx,      sy + 30),
                (sx - 10, sy + 20),
            ]
        pygame.draw.polygon(surface, (255, 220, 50), arrow)

    def draw_hud(self, surface: pygame.Surface, level: int, mode: str):
        W = self.engine.settings.WIDTH
        H = self.engine.settings.HEIGHT

        # Level label (top-left)
        level_surf = self.small.render(f"Level {level}", True, (200, 200, 200))
        surface.blit(level_surf, (16, 16))

        # Mode label (top-right)
        mode_surf = self.small.render(f"[{mode.upper()}]", True, (160, 160, 160))
        mode_rect = mode_surf.get_rect(topright=(W - 16, 16))
        surface.blit(mode_surf, mode_rect)

        # Progress bar (near bottom)
        goal_world_x = self.state.level_goals[level]
        progress = min(self.engine.player.x / goal_world_x, 1.0)

        bar_x, bar_y, bar_w, bar_h = 50, H - 30, W - 100, 8
        pygame.draw.rect(surface, (60, 60, 60), pygame.Rect(bar_x, bar_y, bar_w, bar_h))
        pygame.draw.rect(surface, (80, 200, 120), pygame.Rect(bar_x, bar_y, int(bar_w * progress), bar_h))
