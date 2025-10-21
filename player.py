from circleshape import CircleShape
import pygame
from constants import *
from shot import Shot
class Player(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.rotation = 0
        self.space_was_down = False
        self.shoot_cooldown = 0.0

    # in the player class
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    def draw(self, screen):
        white = (255,255, 255)
        pygame.draw.polygon(screen, white, self.triangle(), 2)
    
    def rotate(self, dt):
        turn = PLAYER_TURN_SPEED * dt
        self.rotation += turn
    
    def update(self, dt):
        keys = pygame.key.get_pressed()
        self.shoot_cooldown = max(0.0, self.shoot_cooldown - dt)
        space_down = keys[pygame.K_SPACE]
        if keys[pygame.K_a]:
            self.rotate(dt)
        if keys[pygame.K_d]:
            self.rotate(dt * -1)
        if keys[pygame.K_w]:
            self.move(dt * -1)
        if keys[pygame.K_s]:
            self.move(dt)
        if keys[pygame.K_SPACE] and self.shoot_cooldown == 0:
            if space_down and not self.space_was_down:
                self.shoot()
                self.shoot_cooldown = 0.2
        self.space_was_down = space_down

    def move(self, dt):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        self.position += forward * PLAYER_SPEED * dt
    def shoot(self):
        new_shot = Shot(self.position.copy())
        new_shot.velocity = pygame.Vector2(0, 1).rotate(self.rotation) * PLAYER_SHOOT_SPEED
        