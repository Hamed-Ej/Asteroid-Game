import random 
import pygame
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from circleshape import CircleShape
from logger import log_event

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen) -> None:
        pygame.draw.circle( surface=screen,
                           color='white',
                           center=self.position,
                           radius=self.radius,
                           width=LINE_WIDTH)
    
    def update(self, dt: float) -> None:
        self.position += self.velocity * dt


    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        
        log_event('asteroid_split')
        angle =random.uniform(20,50)

        vec1 = self.velocity.rotate(angle)
        vec2 = self.velocity.rotate(-1 * angle)
        rad = self.radius - ASTEROID_MIN_RADIUS
        as1 = Asteroid(self.position[0],self.position[1],rad)
        as1.velocity = vec1 * 1.2
        as2 = Asteroid(self.position[0],self.position[1],rad)
        as2.velocity = vec2 * 1.2


