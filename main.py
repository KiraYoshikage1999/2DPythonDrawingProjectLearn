# Project created to test pygame library and draw any funny things to learn how to be Game Dev.
# Import section
import pygame
import sys
from CoordinateFunctions import LineFunctionFile
from CoordinateFunctions import ParabolaFunction

#----------


#Initializing pygame , defining screen , setting caption
# and making another surface for correct draw of coordinate system.

pygame.init()
screen = pygame.display.set_mode((640, 480))
pygame.display.set_caption('Coordinate System')
graph_surface = pygame.Surface(screen.get_size(), pygame.SRCALPHA)
graph_surface.fill((0, 0, 0, 0))

clock = pygame.time.Clock()

#----------


# defining mode (variable) and draw line , all it needs for correct creating function

mode = "menu"
drawLine = False

offsetX = screen.get_width() // 2
offsetY = screen.get_height() // 2

# --------------

def draw_coordinate_system(offsetx, offsety):


    # ось X
    pygame.draw.line(screen, (0, 0, 0),
                    (0, offsety),
                    (screen.get_width(), offsety), 1)

    # Ось Y
    pygame.draw.line(screen, (0, 0, 0),
                     (offsetx, 0),
                     (offsetx, screen.get_height()), 1)

    screen.blit(graph_surface, (0, 0))

def draw_menu(surface):
    font = pygame.font.SysFont(None, 28)
    text = font.render("Press 1 to open coordinate system", True, (0, 0, 0))
    surface.blit(text, (20, 20))


while True:
    #Event Handler
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_1:
                mode = "graphics"
            if event.key == pygame.K_ESCAPE:
                mode = "menu"
            if event.key == pygame.K_2 and mode == "graphics":
                graph_surface.fill((0, 0, 0, 0))
                LineFunctionFile.LineFunction(graph_surface, offsetX, offsetY)
            if event.key == pygame.K_3 and mode == "graphics":
                graph_surface.fill((0, 0, 0, 0))
                ParabolaFunction.parabola_function(graph_surface, offsetX, offsetY)

    #---------------------
    screen.fill((255, 255, 255))
    if mode == "menu":
        draw_menu(screen)

    if mode == "graphics":
        draw_coordinate_system(offsetX, offsetY)


    pygame.display.flip()
    clock.tick(60)
