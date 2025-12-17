import pygame
pygame.init()

# function for drawing line Function type of y = kx + b;
def LineFunction(surface ,offsetX, offsetY):
    # Creating some amount of variables for working of function
    k = 0.2 # Coefficient
    b = 2 # just value
        # borders for function to not create endless function
    x_min = -100
    x_max = 100
    y_min = -100
    y_max = 100

    scale_x = 5 # step for function
    scale_y = 5 # step for function

    lastPoint = None # for correct working

    #----------------------

    # main block of function where is going all math counts.
    for x in range(x_min, x_max + 1):
        y = k * x + b
        px = int(offsetX + x * scale_x)
        py = int(offsetY + y * scale_y)

        if lastPoint is not None:
            pygame.draw.line(surface, (0, 0, 0), lastPoint, (px, py), 2)
            # pygame.draw.line(screen, (0, 0, 0), lastPoint, (px,py), 2)

        lastPoint = (px, py)
    #------------------------
    pygame.display.flip()