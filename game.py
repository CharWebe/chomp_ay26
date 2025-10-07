#import libraries
import pygame

# pygame setup
pygame.init()
WIDTH = 600
HEIGHT = 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
running = True

donkey_surface = pygame.Surface((100,50))
donkey_color = [112, 66, 1]
donkey_surface.fill(donkey_color)
donkey_x = 350
speed = 1

sky_blue = [155,221,255]

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    donkey_x += speed

    # fill the screen with a color to wipe away anything from last frame
    screen.fill(sky_blue)

    #blit in donkey
    screen.blit(donkey_surface,(donkey_x, 100))

    # RENDER YOUR GAME HERE

    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(60)  # limits FPS to 60

pygame.quit()