from circleshape import CircleShape
import pygame
from constants import *
import random
class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        white = (255,255, 255)
        pygame.draw.circle(screen, white, self.position, self.radius, 2)
    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            angle = random.uniform(20, 50)
            x, y, = self.position
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            new_astroid = Asteroid(x, y, new_radius)
            new_astroid.velocity = self.velocity.rotate(angle) * 1.2
            x_two, y_two = self.position
            new_asteroid_two = Asteroid(x_two, y_two, new_radius)
            new_asteroid_two.velocity = self.velocity.rotate(angle * -1) * 1.2