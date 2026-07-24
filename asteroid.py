from circleshape import CircleShape
import pygame
import random

from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        child_asteroid_1 = self.velocity.rotate(random.uniform(20, 50))
        child_asteroid_2 = self.velocity.rotate(-random.uniform(20, 50))
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        child_1 = Asteroid(self.position[0], self.position[1],new_radius)
        child_1.velocity = child_asteroid_1 * 1.2
        child_2 = Asteroid(self.position[0], self.position[1], new_radius)
        child_2.velocity = child_asteroid_2 * 1.2
