
import pygame

def main():
    # Initialize pygame and create the screen
    pygame.init()
    screen = pygame.display.set_mode((640, 480))
    canvas = pygame.Surface((640, 480))
    canvas.fill((255, 255, 255))
    clock = pygame.time.Clock()

    # Define colors
    BLACK = (0, 0, 0)
    WHITE = (255, 255, 255)
    RED = (255, 0, 0)
    GREEN = (0, 255, 0)
    BLUE = (0, 0, 255)
    YELLOW = (255, 255, 0)

    cur_color = BLACK
    colors = [BLACK, RED, GREEN, BLUE, YELLOW]

    # ____draw color palette
    for i in range(len(colors)):
        pygame.draw.rect(canvas, colors[i], (20 + 50 * i, 15, 30, 30))

    # Drawing variables
    radius = 15
    points = []
    drawing = False
    tool = 'brush'
    start_pos = None
    end_pos = None

    # main game loop
    while True:
        pressed = pygame.key.get_pressed()

        alt_held = pressed[pygame.K_LALT] or pressed[pygame.K_RALT]
        ctrl_held = pressed[pygame.K_LCTRL] or pressed[pygame.K_RCTRL]

        for event in pygame.event.get():

            # close the program
            if event.type == pygame.QUIT:
                return

            # select tools and handle exit keys
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_w and ctrl_held:
                    return
                if event.key == pygame.K_F4 and alt_held:
                    return
                if event.key == pygame.K_ESCAPE:
                    return

                if event.key == pygame.K_p:
                    tool = 'brush'
                elif event.key == pygame.K_r:
                    tool = 'rectangle'
                elif event.key == pygame.K_c:
                    tool = 'circle'
                elif event.key == pygame.K_e:
                    tool = 'eraser'
                elif event.key == pygame.K_s:
                    tool = 'square'
                elif event.key == pygame.K_t:
                    tool = 'right triangle'
                elif event.key == pygame.K_l:
                    tool = 'equilateral triangle'
                elif event.key == pygame.K_h:
                    tool = 'rhombus'

            # mouse button pressed
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:

                    palette_clicked = False

                    # Check whether a color was selected
                    for i in range(len(colors)):
                        rect = pygame.Rect(20 + i * 50, 15, 30, 30)

                        if rect.collidepoint(event.pos):
                            cur_color = colors[i]
                            palette_clicked = True
                            break

                    # Start drawing if palette was not clicked
                    if not palette_clicked:
                        drawing = True

                        if tool == 'brush':
                            points = [event.pos]
                        elif tool == 'rectangle':
                            start_pos = event.pos
                        elif tool == 'circle':
                            start_pos = event.pos
                        elif tool == 'square':
                            start_pos = event.pos
                        elif tool == 'right triangle':
                            start_pos = event.pos
                        elif tool == 'equilateral triangle':
                            start_pos = event.pos
                        elif tool == 'rhombus':
                            start_pos = event.pos

            # mouse button released
            if event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:

                    # draw final rectangle on canvas
                    if tool == 'rectangle' and start_pos is not None:
                        end_pos = event.pos

                        x = min(start_pos[0], end_pos[0])
                        y = min(start_pos[1], end_pos[1])

                        width = abs(end_pos[0] - start_pos[0])
                        height = abs(end_pos[1] - start_pos[1])

                        pygame.draw.rect(canvas, cur_color, (x, y, width, height))

                    # draw final circle on canvas
                    elif tool == 'circle' and start_pos is not None:
                        end_pos = event.pos

                        center_x = int((end_pos[0] + start_pos[0]) / 2)
                        center_y = int((end_pos[1] + start_pos[1]) / 2)

                        circle_radius = int(
                            (((end_pos[0] - start_pos[0]) ** 2 +
                              (end_pos[1] - start_pos[1]) ** 2) ** 0.5) / 2
                        )

                        pygame.draw.circle(
                            canvas, cur_color,
                            (center_x, center_y), circle_radius
                        )

                    # draw final square on canvas
                    elif tool == 'square' and start_pos is not None:
                        end_pos = event.pos

                        x = min(start_pos[0], end_pos[0])
                        y = min(start_pos[1], end_pos[1])

                        side = max(
                            abs(start_pos[0] - end_pos[0]), 
                            abs(start_pos[1] - end_pos[1])
                        )
                        pygame.draw.rect(canvas, cur_color, (x,y,side,side))

                    # draw final right tr on canvas                        
                    elif tool == 'right triangle' and start_pos is not None:
                        end_pos = event.pos

                        points = [
                            start_pos,
                            (end_pos[0], start_pos[1]),
                            (start_pos[0], end_pos[1])
                        ]

                        pygame.draw.polygon(canvas, cur_color, points)

                    # draw final equlateral on canvas
                    elif tool == 'equilateral triangle' and start_pos is not None:
                        end_pos = event.pos
                        
                        x1 = min(start_pos[0], end_pos[0])
                        x2 = max(start_pos[0], end_pos[0])
                        a = x2 - x1
                        height = int((3 ** 0.5 / 2) * a)
                        mid = (x1 + x2) // 2

                        y = start_pos[1]
                        points = [
                          (x1,y),
                          (x2, y),
                          (mid, y - height)
                        ]
                        pygame.draw.polygon(canvas, cur_color, points)

                    # draw final rhombus on canvas 
                    elif tool == 'rhombus' and start_pos is not None:
                        end_pos = event.pos

                        center_x = (start_pos[0] + end_pos[0]) // 2
                        center_y = (start_pos[1] + end_pos[1]) // 2

                        points = [
                            (start_pos[0], center_y),
                            (center_x, start_pos[1]),
                            (end_pos[0], center_y),
                            (center_x, end_pos[1])
                        ]
                        pygame.draw.polygon(canvas, cur_color, points)



                    drawing = False
                    start_pos = None

            # draw with brush or eraser while mouse moves
            if event.type == pygame.MOUSEMOTION and drawing and tool in ['brush', 'eraser']:
                points.append(event.pos)

                if len(points) >= 2:
                    drawLineBetween(
                        canvas,
                        points[-2],
                        points[-1],
                        radius,
                        cur_color if tool == 'brush' else WHITE
                    )

        # display saved drawing
        screen.blit(canvas, (0, 0))

        # preview rectangle
        if tool == 'rectangle' and start_pos is not None:
            mouse_pos = pygame.mouse.get_pos()

            x = min(start_pos[0], mouse_pos[0])
            y = min(start_pos[1], mouse_pos[1])

            width = abs(mouse_pos[0] - start_pos[0])
            height = abs(mouse_pos[1] - start_pos[1])

            pygame.draw.rect(screen, cur_color, (x, y, width, height), 2)

        # preview circle
        if tool == 'circle' and start_pos is not None:
            mouse_pos = pygame.mouse.get_pos()

            center_x = int((start_pos[0] + mouse_pos[0]) / 2)
            center_y = int((start_pos[1] + mouse_pos[1]) / 2)

            circle_radius = int(
                (((mouse_pos[0] - start_pos[0]) ** 2 +
                  (mouse_pos[1] - start_pos[1]) ** 2) ** 0.5) / 2
            )

            pygame.draw.circle(
                screen, cur_color,
                (center_x, center_y), circle_radius, 2
            )

        # priview square
        if tool == 'square' and start_pos is not None:
            mouse_pos = pygame.mouse.get_pos()

            x = min(start_pos[0], mouse_pos[0])
            y = min(start_pos[1], mouse_pos[1])

            side = max(
                abs(mouse_pos[0] - start_pos[0]),
                abs(mouse_pos[1] - start_pos[1])
            )
            pygame.draw.rect(screen, cur_color, (x,y,side,side), 2)

        # preview right tr
        if tool == 'right triangle' and start_pos is not None:
            mouse_pos = pygame.mouse.get_pos()

            points = [
                start_pos,
                (mouse_pos[0], start_pos[1]),
                (start_pos[0], mouse_pos[1])
            ]
            pygame.draw.polygon(screen, cur_color, points, 2)

        #preview equilateral
        if tool == 'equilateral triangle' and start_pos is not None:
            mouse_pos = pygame.mouse.get_pos()
            x1 = min(start_pos[0], mouse_pos[0])
            x2 = max(start_pos[0], mouse_pos[0])

            a = x2 - x1
            height = (a * (3)**0.5) // 2
            mid = (x1 + x2) // 2

            y = start_pos[1]

            points = [
                (x1, y),
                (x2, y),
                (mid, y - height)
            ]
            pygame.draw.polygon(screen, cur_color,points,2)

        # preview rhombus
        if tool == 'rhombus' and start_pos is not None:
            mouse_pos = pygame.mouse.get_pos()

            center_x = (start_pos[0] + mouse_pos[0]) // 2
            center_y = (start_pos[1] + mouse_pos[1]) // 2

            points = [
                (start_pos[0], center_y),
                (center_x, start_pos[1]),
                (mouse_pos[0], center_y),
                (center_x, mouse_pos[1])
            ]
            pygame.draw.polygon(screen, cur_color,points,2)

        # update the display
        pygame.display.flip()
        clock.tick(60)


# function for drawing lines between mouse positions
def drawLineBetween(screen, start, end, width, color):
    dx = start[0] - end[0]
    dy = start[1] - end[1]
    iterations = max(abs(dx), abs(dy))

    # draw small circles between two points to create a continuous line
    if iterations == 0:
        pygame.draw.circle(screen, color, start, width)
        return

    for i in range(iterations + 1):
        progress = i / iterations
        x = int((1 - progress) * start[0] + progress * end[0])
        y = int((1 - progress) * start[1] + progress * end[1])
        pygame.draw.circle(screen, color, (x, y), width)


main()
