import pygame
import random
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x,y,radius)
    
    def draw(self, screen):
        pygame.draw.circle(surface=screen, color="white", center = self.position, radius=self.radius, width=LINE_WIDTH)
        
    def update(self,dt):
        self.position += self.velocity * dt
        
    def split(self):
        radius = self.radius
        position = self.position
        velocity = self.velocity
        self.kill()
        if radius == ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            angle = random.uniform(20,50)
            velocity_a = velocity.rotate(angle)
            velocity_b = velocity.rotate(-angle)
            new_radius = radius - ASTEROID_MIN_RADIUS
            asteroid_a = Asteroid(position.x, position.y, new_radius)
            asteroid_b = Asteroid(position.x, position.y, new_radius)
            asteroid_a.velocity = velocity_a*1.2
            asteroid_b.velocity = velocity_b*1.2
            