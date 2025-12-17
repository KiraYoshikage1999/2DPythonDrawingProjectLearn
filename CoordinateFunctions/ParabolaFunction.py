import pygame
pygame.init()

def parabola_function(surface, offsetX, offsetY):

    # borders for function to not create endless function
    x_min = -100
    x_max = 100


    scale_x = 5 # step for function
    scale_y = 0.5 # step for function

    lastPoint = None

    for x in range(x_min, x_max + 1):
        y = x ** 2
        px = int(offsetX + x * scale_x)
        py = int(offsetY - y * scale_y)

        if lastPoint is not None:
            pygame.draw.line(surface, (0, 0, 0), lastPoint, (px, py), 2)
        lastPoint = (px, py)
    # ------------------------
    pygame.display.flip()
