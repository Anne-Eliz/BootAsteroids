import pygame
import random

from BootAsteroids.circleShape import CircleShape
from BootAsteroids.logger import log_event
from constants import *
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):

        self.kill()

        if self.radius < ASTEROID_MIN_RADIUS:
            return

        else:
            log_event("asteroid_split")
            print("log event - asteroid_split")

            asteroidNewRadius = self.radius - ASTEROID_MIN_RADIUS
            asteroidRotateAngle = random.uniform(20, 50)
            newAsteroid1 = Asteroid(self.position.x, self.position.y, asteroidNewRadius)
            newAsteroid1.velocity = self.velocity.rotate(asteroidRotateAngle) * 1.2
            newAsteroid2 = Asteroid(self.position.x, self.position.y, asteroidNewRadius)
            newAsteroid2.velocity = self.velocity.rotate(-asteroidRotateAngle) * 1.2








