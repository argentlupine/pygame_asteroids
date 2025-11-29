from circleshape import CircleShape
from constants import *
import pygame
from shot import Shot
from time import sleep

class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.cooldown_timer = 0

    # in the Player class
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    def draw(self, screen):
        pygame.draw.polygon(
            surface=screen,
            color="white",
            points=self.triangle(),
            width=LINE_WIDTH
        )
    
    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt

    
    def move(self, dt):
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector


    def shoot(self):
        if self.cooldown_timer > 0:
            pass    
        else:
            self.cooldown_timer = PLAYER_SHOOT_COOLDOWN_SECONDS
            bullet = Shot(x=self.position.x, y=self.position.y)
            bullet_vector = pygame.Vector2(0, 1)
            rotated_bullet = bullet_vector.rotate(self.rotation)
            bullet_speed = rotated_bullet * PLAYER_SHOOT_SPEED
            bullet.velocity += bullet_speed


    def update(self, dt):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a]:
            self.rotate(dt)
        if keys[pygame.K_d]:
            self.rotate(-dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_SPACE]:
            self.shoot()