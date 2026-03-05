import pygame
from player import Player

SCREEN = (800, 600)
BLACK = (0, 0, 0)
pygame.init()
window = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Spritesheet Demo")

player = Player(SCREEN[0]/2, SCREEN[1]/2)
clock = pygame.time.Clock()  # ← Add this line
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                player.jump()  # ← Spacebar here!

    # Get all currently pressed keys
    keys = pygame.key.get_pressed()

    # Check arrow keys and set velocity/animation
    if keys[pygame.K_LEFT]:
        player.velocity_x = -3
        player.facing_right = False
        if player.on_ground:  # ← Only change animation if on ground
            player.current_animation = "walk"
    elif keys[pygame.K_RIGHT]:
        player.velocity_x = 3
        player.facing_right = True
        if player.on_ground:  # ← Only change animation if on ground
            player.current_animation = "walk"
    else:
        player.velocity_x = 0
        if player.on_ground:  # ← Only change animation if on ground
            player.current_animation = "stand"
            player.current_frame = 0

    # Update the player
    player.update()

    window.fill(BLACK)
    window.blit(player.image, player.rect)
    clock.tick(60)
    pygame.display.flip()
pygame.quit()
