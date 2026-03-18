import pygame
from settings import gameSettings, PLAYER_SPAWN_X, PLAYER_SPAWN_Y, CAMERA_LEAD
from ui.user_interface import userInterfaceState, userInterfaceRender
from entities.player import Player


class gameEngine:
    def __init__(self, settings: gameSettings):

        pygame.init()
        pygame.mixer.init()

        self.settings = settings
        self.screen = pygame.display.set_mode((settings.WIDTH, settings.HEIGHT))
        pygame.display.set_caption(settings.screen_title)

        self.clock = pygame.time.Clock()
        self.dt = 0

        self.ui_state = userInterfaceState()
        self.ui_render = userInterfaceRender(self, self.ui_state)

        self.player = Player(PLAYER_SPAWN_X, PLAYER_SPAWN_Y)

        self.running = True
        self.showing_welcome = True
        self.showing_level_intro = False
        self.main_running = False
        self.game_over = False
        self.camera_x = 0
        self.current_level = 1

        self.showing_settings = False
        self.settings_selected_index = 0  # 0 = Continue, 1 = New Game
        self.settings_hold_time = 0.0
        self.settings_hold_threshold = 1.5  # seconds to confirm
        self.settings_button_down = False

        self.run()

    # ----------------------------
    # PLAYER RESET
    # ----------------------------

    def _reset_player(self, direction=1):
        self.player.x = PLAYER_SPAWN_X
        self.player.y = PLAYER_SPAWN_Y
        self.player.vx = 0
        self.player.vy = 0
        self.player.on_ground = True
        self.player.direction = direction

    # ----------------------------
    # LEVEL CONTROL (single source of truth)
    # ----------------------------

    def advance_level(self):
        try:
            self.current_level += 1
            self.ui_state.button_mode = self.ui_state.level_modes[self.current_level]

            spawn_dir = self.ui_state.level_spawn_directions[self.current_level]
            self._reset_player(direction=spawn_dir)

            self.player.auto_walk = (self.ui_state.button_mode == "jump")

            # Switch to level intro state
            self.main_running = False
            self.showing_level_intro = True

        except (KeyError, IndexError):
            self.game_over = True

    def update_camera(self):
        screen_center_x = self.settings.WIDTH // CAMERA_LEAD
        self.camera_x = self.player.x - screen_center_x

        # Clamp so camera never goes before level start
        if self.camera_x < 0:
            self.camera_x = 0

    def check_level_completion(self):
        goal = self.ui_state.level_goals[self.current_level]
        if self.player.x >= goal:
            self.advance_level()

    def confirm_settings_selection(self):
        if self.settings_selected_index == 0:
            # Continue
            self.showing_settings = False
            self.showing_level_intro = True

        elif self.settings_selected_index == 1:
            # New Game
            self.current_level = 1
            self.ui_state.button_mode = self.ui_state.level_modes[1]
            self._reset_player()
            self.player.auto_walk = False
            self.showing_settings = False
            self.showing_level_intro = True

        self.settings_button_down = False
        self.settings_hold_time = 0.0

    # ----------------------------
    # INPUT
    # ----------------------------

    def handle_action_button(self):
        mode = self.ui_state.button_mode

        if mode == "walk":
            self.player.vx = self.player.speed_walk * self.player.direction

        elif mode == "run":
            self.player.vx = self.player.speed_run * self.player.direction

        elif mode == "switch":
            self.player.direction *= -1
            self.player.vx = self.player.speed_walk * self.player.direction

        elif mode == "jump":
            if self.player.on_ground:
                self.player.vy = self.player.jump_velocity
                self.player.on_ground = False

    # ----------------------------
    # MAIN LOOP
    # ----------------------------

    def run(self):
        while self.running:

            # Update gameplay only when active
            if self.main_running:
                self.player.update(self.dt)
                self.update_camera()
                self.check_level_completion()

            if self.showing_settings and self.settings_button_down:
                self.settings_hold_time += self.dt

                if self.settings_hold_time >= self.settings_hold_threshold:
                    self.confirm_settings_selection()

            # Events
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

                # Welcome screen: assign button
                if self.showing_welcome and event.type == pygame.KEYDOWN:
                    self.ui_state.reassign_button(event.key)
                    self.showing_welcome = False
                    self.showing_settings = True

                # Level intro: press action button to start
                elif self.showing_level_intro and event.type == pygame.KEYDOWN:
                    if event.key == self.ui_state.button:
                        self.showing_level_intro = False
                        self.main_running = True

                # Gameplay input
                elif self.main_running and event.type == pygame.KEYDOWN:
                    if event.key == self.ui_state.button:
                        self.handle_action_button()

                elif self.main_running and event.type == pygame.KEYUP:
                    if event.key == self.ui_state.button:
                        if self.ui_state.button_mode != "jump":
                            self.player.vx = 0

                elif self.showing_settings and event.type == pygame.KEYDOWN:
                    if event.key == self.ui_state.button:
                        self.settings_button_down = True
                        self.settings_hold_time = 0.0

                elif self.showing_settings and event.type == pygame.KEYUP:
                    if event.key == self.ui_state.button:
                        # If released early → toggle selection
                        if self.settings_hold_time < self.settings_hold_threshold:
                            self.settings_selected_index = (
                                self.settings_selected_index + 1
                            ) % 2

                        self.settings_button_down = False
                        self.settings_hold_time = 0.0

            # Drawing
            if self.showing_welcome:
                self.ui_render.draw_welcome(self.screen)

            elif self.showing_level_intro:
                self.ui_render.draw_level_intro(
                    self.screen,
                    self.current_level,
                    self.ui_state.button_mode
                )

            elif self.main_running:
                self.ui_render.draw_level_actual(
                    self.screen,
                    self.current_level,
                    self.ui_state.button_mode
                )

            elif self.showing_settings:
                progress = min(
                    self.settings_hold_time / self.settings_hold_threshold,
                    1.0
                )

                self.ui_render.draw_settings(
                    self.screen,
                    progress,
                    self.settings_selected_index
                )

            elif self.game_over:
                self.ui_render.draw_game_ended(self.screen)

            pygame.display.flip()
            self.dt = self.clock.tick(60) / 1000.0
