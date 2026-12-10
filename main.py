import pygame

pygame.init()


# Fenster
RESOLUTION = (1024, 768)
pygame.display.set_mode(RESOLUTION)


# GAME LOOP
while True:
    
    # EVENT handler
    for even in  pygame.event.get:
        if event.type == pygame.QUIT:
            exit()
