import pygame

class Player(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        # Load individual images directly
        self.animations = {
            'stand': [
                self.load_and_scale('sprites/adventBoy_stand1.png'),
                self.load_and_scale('sprites/adventBoy_stand2.png')],
            'walk': [
                self.load_and_scale('sprites/adventBoy_walk1.png'),
                self.load_and_scale('sprites/adventBoy_walk2.png'),
                self.load_and_scale('sprites/adventBoy_walk3.png')],
            'jump': [
                self.load_and_scale('sprites/adventBoy_jump.png')]
        }
        self.image = self.animations['stand'][0]
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

        ## for animating stand/move
        self.current_animation = 'stand'
        self.current_frame = 0
        self.animation_counter = 0
        self.animation_speed = 10
        self.velocity_x = 0
        self.velocity_y = 0

        ## for animating jumping
        self.on_ground = True  # Tracks if player can jump
        self.gravity = 0.8  # Downward acceleration
        self.jump_strength = -15  # Initial jump velocity (negative = up)

        ## direction facing
        self.facing_right = True

    def load_and_scale(self, filename, scale_factor=0.75):
        """Load an image and scale it down"""
        image = pygame.image.load(filename)
        width = int(image.get_width() * scale_factor)
        height = int(image.get_height() * scale_factor)
        return pygame.transform.scale(image, (width, height))

    def update(self):
        # Apply gravity
        self.velocity_y += self.gravity

        # Update position based on velocity
        self.rect.x += self.velocity_x
        self.rect.y += self.velocity_y

        # Ground collision (bottom of screen)
        if self.rect.bottom >= 550:  # Your screen height
            self.rect.bottom = 550
            self.velocity_y = 0
            self.on_ground = True
        else:
            self.on_ground = False  # In the air

        # Handle animation frame cycling
        self.animation_counter += 1
        if self.animation_counter >= self.animation_speed:
            self.animation_counter = 0
            self.current_frame += 1
            if self.current_frame >= len(self.animations[self.current_animation]):
                self.current_frame = 0
            self.image = self.animations[self.current_animation][self.current_frame]

            # Flip image if facing left
            if not self.facing_right:
                self.image = pygame.transform.flip(self.image, True, False)

    def jump(self):
        if self.on_ground:
            self.velocity_y = self.jump_strength
            self.on_ground = False
            self.current_animation = 'jump'
            self.current_frame = 0

            # Set the jump image immediately
            self.image = self.animations['jump'][0]

            # Flip if facing left
            if not self.facing_right:
                self.image = pygame.transform.flip(self.image, True, False)