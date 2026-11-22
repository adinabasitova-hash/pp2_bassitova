
import pygame
from datetime import datetime

pygame.init()
screen = pygame.display.set_mode((1000, 760))
pygame.display.set_caption('My Paint')
font = pygame.font.SysFont(None, 30)

white = (255, 255, 255)
canvas = pygame.Surface((1000, 700))
canvas.fill(white)

running = True

drawing = False
last_pos = None

line_mode = False
line_start = None
line_end = None

rect_mode = False
rect_start = None
rect_end = None

circle_mode = False
circle_start = None
circle_end = None

eraser_mode = False
fill_mode = False

text_mode = False
text_input = ''
text_start = None

shape_mode = None
shape_start = None
shape_end = None

BLACK = (0, 0, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)
YELLOW = (255, 255, 0)

colors = [BLACK, RED, BLUE, GREEN, YELLOW]
cur_color = BLACK
brush_size = 2

toolbar = pygame.Rect(0, 0, 1000, 60)


def flood_fill(x, y):
    target_color = canvas.get_at((x, y))

    if target_color == cur_color:
        return

    pixels = [(x, y)]

    while pixels:
        x, y = pixels.pop()

        if x < 0 or x >= 1000 or y < 0 or y >= 700:
            continue

        if canvas.get_at((x, y)) == target_color:
            canvas.set_at((x, y), cur_color)

            pixels.append((x + 1, y))
            pixels.append((x - 1, y))
            pixels.append((x, y + 1))
            pixels.append((x, y - 1))


def get_shape_points(mode, start, end):
    x1, y1 = start
    x2, y2 = end

    if mode == "square":
        side = max(abs(x2 - x1), abs(y2 - y1))

        if x2 < x1:
            x2 = x1 - side
        else:
            x2 = x1 + side

        if y2 < y1:
            y2 = y1 - side
        else:
            y2 = y1 + side

        return [
            (x1, y1),
            (x2, y1),
            (x2, y2),
            (x1, y2)
        ]

    elif mode == "right_triangle":
        return [
            (x1, y1),
            (x2, y1),
            (x2, y2)
        ]

    elif mode == "triangle":
        width = abs(x2 - x1)
        height = width * (3 ** 0.5) / 2

        middle = int((x1 + x2) / 2)

        if y2 < y1:
            apex_y = int(y1 - height)
        else:
            apex_y = int(y1 + height)

        return [
            (x1, y1),
            (x2, y1),
            (middle, apex_y)
        ]

    elif mode == "rhombus":
        left = min(x1, x2)
        right = max(x1, x2)
        top = min(y1, y2)
        bottom = max(y1, y2)

        middle_x = int((left + right) / 2)
        middle_y = int((top + bottom) / 2)

        return [
            (middle_x, top),
            (right, middle_y),
            (middle_x, bottom),
            (left, middle_y)
        ]


while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:

            if event.button == 1:

                if event.pos[1] < 60:
                    for i in range(len(colors)):
                        rect = pygame.Rect(20 + i * 50, 15, 30, 30)

                        if rect.collidepoint(event.pos):
                            cur_color = colors[i]

                else:
                    if text_mode:
                        text_start = (event.pos[0], event.pos[1] - 60)

                    elif fill_mode:
                        flood_fill(event.pos[0], event.pos[1] - 60)

                    elif line_mode:
                        line_start = (event.pos[0], event.pos[1] - 60)

                    elif rect_mode:
                        rect_start = (event.pos[0], event.pos[1] - 60)

                    elif circle_mode:
                        circle_start = (event.pos[0], event.pos[1] - 60)

                    elif shape_mode is not None:
                        shape_start = (event.pos[0], event.pos[1] - 60)

                    else:
                        drawing = True
                        last_pos = (event.pos[0], event.pos[1] - 60)

        if event.type == pygame.MOUSEBUTTONUP:

            if event.button == 1:

                if line_mode and line_start is not None:
                    line_end = (event.pos[0], event.pos[1] - 60)

                    pygame.draw.line(
                        canvas, cur_color,
                        line_start, line_end, brush_size
                    )

                    line_start = None

                elif rect_mode and rect_start is not None:
                    rect_end = (event.pos[0], event.pos[1] - 60)

                    x = min(rect_start[0], rect_end[0])
                    y = min(rect_start[1], rect_end[1])

                    width = abs(rect_end[0] - rect_start[0])
                    height = abs(rect_end[1] - rect_start[1])

                    pygame.draw.rect(
                        canvas, cur_color,
                        (x, y, width, height), brush_size
                    )

                    rect_start = None

                elif circle_mode and circle_start is not None:
                    circle_end = (event.pos[0], event.pos[1] - 60)

                    radius = int((
                        (circle_end[0] - circle_start[0]) ** 2 +
                        (circle_end[1] - circle_start[1]) ** 2
                    ) ** 0.5)

                    pygame.draw.circle(
                        canvas, cur_color,
                        circle_start, radius, brush_size
                    )

                    circle_start = None

                elif shape_mode is not None and shape_start is not None:
                    shape_end = (event.pos[0], event.pos[1] - 60)

                    points = get_shape_points(
                        shape_mode, shape_start, shape_end
                    )

                    pygame.draw.polygon(
                        canvas, cur_color, points, brush_size
                    )

                    shape_start = None

                else:
                    drawing = False
                    last_pos = None

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_s and pygame.key.get_mods() & pygame.KMOD_CTRL:
                timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
                pygame.image.save(canvas, f'paint_{timestamp}.png')

            if text_mode:

                if event.key == pygame.K_ESCAPE:
                    text_input = ''
                    text_mode = False
                    text_start = None

                elif text_start is not None:

                    if event.key == pygame.K_BACKSPACE:
                        text_input = text_input[:-1]

                    elif event.key == pygame.K_RETURN:
                        text_surface = font.render(text_input, True, cur_color)
                        canvas.blit(text_surface, text_start)

                        text_mode = False
                        text_input = ''
                        text_start = None

                    elif not (pygame.key.get_mods() & (pygame.KMOD_CTRL | pygame.KMOD_ALT)):
                        text_input += event.unicode

            else:

                if event.key == pygame.K_1:
                    brush_size = 2

                elif event.key == pygame.K_2:
                    brush_size = 5

                elif event.key == pygame.K_3:
                    brush_size = 10

                elif event.key == pygame.K_p:
                    line_mode = False
                    rect_mode = False
                    circle_mode = False
                    eraser_mode = False
                    fill_mode = False
                    text_mode = False
                    shape_mode = None

                elif event.key == pygame.K_l:
                    line_mode = True
                    rect_mode = False
                    circle_mode = False
                    eraser_mode = False
                    fill_mode = False
                    shape_mode = None

                elif event.key == pygame.K_r:
                    line_mode = False
                    rect_mode = True
                    circle_mode = False
                    eraser_mode = False
                    fill_mode = False
                    shape_mode = None

                elif event.key == pygame.K_c:
                    line_mode = False
                    rect_mode = False
                    circle_mode = True
                    eraser_mode = False
                    fill_mode = False
                    shape_mode = None

                elif event.key == pygame.K_e:
                    line_mode = False
                    rect_mode = False
                    circle_mode = False
                    eraser_mode = True
                    fill_mode = False
                    shape_mode = None

                elif event.key == pygame.K_f:
                    line_mode = False
                    rect_mode = False
                    circle_mode = False
                    eraser_mode = False
                    fill_mode = True
                    shape_mode = None

                elif event.key == pygame.K_t:
                    line_mode = False
                    rect_mode = False
                    circle_mode = False
                    eraser_mode = False
                    fill_mode = False
                    text_mode = True
                    text_input = ''
                    text_start = None
                    shape_mode = None

                elif event.key == pygame.K_q:
                    line_mode = False
                    rect_mode = False
                    circle_mode = False
                    eraser_mode = False
                    fill_mode = False
                    shape_mode = "square"

                elif event.key == pygame.K_a:
                    line_mode = False
                    rect_mode = False
                    circle_mode = False
                    eraser_mode = False
                    fill_mode = False
                    shape_mode = "right_triangle"

                elif event.key == pygame.K_g:
                    line_mode = False
                    rect_mode = False
                    circle_mode = False
                    eraser_mode = False
                    fill_mode = False
                    shape_mode = "triangle"

                elif event.key == pygame.K_h:
                    line_mode = False
                    rect_mode = False
                    circle_mode = False
                    eraser_mode = False
                    fill_mode = False
                    shape_mode = "rhombus"

                if event.key in (pygame.K_p, pygame.K_l, pygame.K_r,
                                 pygame.K_c, pygame.K_e, pygame.K_f,
                                 pygame.K_t, pygame.K_q, pygame.K_a,
                                 pygame.K_g, pygame.K_h):

                    line_start = None
                    rect_start = None
                    circle_start = None
                    shape_start = None
                    drawing = False
                    last_pos = None

    if drawing:
        mouse_pos = pygame.mouse.get_pos()
        cur_pos = (mouse_pos[0], mouse_pos[1] - 60)

        if mouse_pos[1] >= 60:

            if eraser_mode:
                pygame.draw.line(
                    canvas, white, last_pos, cur_pos, brush_size * 3
                )

            else:
                pygame.draw.line(
                    canvas, cur_color, last_pos, cur_pos, brush_size
                )

            last_pos = cur_pos

    if line_mode and line_start is not None:
        mouse_pos = pygame.mouse.get_pos()
        line_end = (mouse_pos[0], mouse_pos[1] - 60)

    if rect_mode and rect_start is not None:
        mouse_pos = pygame.mouse.get_pos()
        rect_end = (mouse_pos[0], mouse_pos[1] - 60)

    if circle_mode and circle_start is not None:
        mouse_pos = pygame.mouse.get_pos()
        circle_end = (mouse_pos[0], mouse_pos[1] - 60)

        radius = int((
            (circle_end[0] - circle_start[0]) ** 2 +
            (circle_end[1] - circle_start[1]) ** 2
        ) ** 0.5)

    if shape_mode is not None and shape_start is not None:
        mouse_pos = pygame.mouse.get_pos()
        shape_end = (mouse_pos[0], mouse_pos[1] - 60)

    screen.fill((200, 200, 200))
    pygame.draw.rect(screen, (100, 100, 100), toolbar)

    for i in range(len(colors)):
        pygame.draw.rect(screen, colors[i], (20 + i * 50, 15, 30, 30))

    screen.blit(canvas, (0, 60))

    if line_mode and line_start is not None:
        pygame.draw.line(
            screen, cur_color,
            (line_start[0], line_start[1] + 60),
            (line_end[0], line_end[1] + 60),
            brush_size
        )

    if rect_mode and rect_start is not None:
        x = min(rect_start[0], rect_end[0])
        y = min(rect_start[1], rect_end[1])

        width = abs(rect_end[0] - rect_start[0])
        height = abs(rect_end[1] - rect_start[1])

        pygame.draw.rect(
            screen, cur_color,
            (x, y + 60, width, height), brush_size
        )

    if circle_mode and circle_start is not None:
        pygame.draw.circle(
            screen, cur_color,
            (circle_start[0], circle_start[1] + 60),
            radius, brush_size
        )

    if text_mode and text_start is not None:
        text_surface = font.render(text_input, True, cur_color)

        screen.blit(
            text_surface,
            (text_start[0], text_start[1] + 60)
        )

    if shape_mode is not None and shape_start is not None:
        points = get_shape_points(
            shape_mode, shape_start, shape_end
        )

        screen_points = [(x, y + 60) for x, y in points]

        pygame.draw.polygon(
            screen, cur_color, screen_points, brush_size
        )

    pygame.display.flip()

pygame.quit()
