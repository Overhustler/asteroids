from circleshape import CircleShape
import pygame
from constants import *
class Shot(CircleShape):
    def __init__(self, pos):
        x, y = pos
        super().__init__(x, y, SHOT_RADIUS)
        self.velocity = pygame.Vector2(0, 0)
    def draw(self, screen):
        white = (255,255, 255)
        pygame.draw.circle(screen, white, self.position, int(self.radius), 2)
    def update(self, dt):
        self.position += self.velocity * dt