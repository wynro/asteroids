import pygame

from circleshape import CircleShape

from constants import SHOT_RADIUS, PLAYER_SHOT_SPEED


class Shot(CircleShape):
    def __init__(self, x, y, direction):
        super().__init__(x, y, SHOT_RADIUS)
        self.velocity = direction * PLAYER_SHOT_SPEED
        print(self.velocity)

    def draw(self, screen):
        return pygame.draw.circle(screen, "red", self.position, 20, width=20)

    def update(self, dt):
        self.position += self.velocity * dt
