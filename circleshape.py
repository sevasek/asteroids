import pygame
import constants  # Import module instead of specific values

# Base class for game objects
class CircleShape(pygame.sprite.Sprite):
    def __init__(self, x, y, radius):
        if hasattr(self, "containers"):
            super().__init__(self.containers)
        else:
            super().__init__()

        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius

    def draw(self, screen):
        # must override
        pass

    def update(self, dt):
        # must override
        pass

    def wrap_position(self):
        if self.position.x < -self.radius:
            self.position.x = constants.SCREEN_WIDTH + self.radius
        elif self.position.x > constants.SCREEN_WIDTH + self.radius:
            self.position.x = -self.radius
        if self.position.y < -self.radius:
            self.position.y = constants.SCREEN_HEIGHT + self.radius
        elif self.position.y > constants.SCREEN_HEIGHT + self.radius:
            self.position.y = -self.radius

    def collides_with(self, other):
        distance = self.position.distance_to(other.position)
        if distance <= self.radius + other.radius:
            return True
        return False