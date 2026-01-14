class Player:
    def __init__(self, x, y):
        self.x = x
        self.y = y

        self.speed_walk = 120
        self.speed_run = 260
        self.jump_velocity = -350

        self.vx = 0
        self.vy = 0
        self.on_ground = True
        self.direction = 1  # 1 = right, -1 = left

    def update(self, dt):
        
        # gravity
        if not self.on_ground:
            self.vy += 900 * dt
            self.y += self.vy * dt

            if self.y >= 400:  # ground level
                self.y = 400
                self.vy = 0
                self.on_ground = True

        self.x += self.vx * dt
