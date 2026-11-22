import pygame
from clock import time_angle

pygame.init()

WIDTH, HEIGHT = 800, 600
center = (WIDTH // 2, HEIGHT // 2)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mickey's Clock")

main = pygame.transform.smoothscale(
    pygame.image.load("images/clock.png").convert_alpha(),
    (WIDTH, HEIGHT)
)

SEC_PIVOT = None
MIN_PIVOT = None

SEC_BASE = 60
MIN_BASE = -50


def load_hand(path, pivot, corner):
    img = pygame.image.load(path).convert_alpha()
    img = img.subsurface(img.get_bounding_rect()).copy()

    w, h = img.get_size()

    if pivot is None:
        R = 8
        pivot = (R if corner == "bl" else w - R, h - R)

    px, py = pivot

    cw = 2 * max(px, w - px)
    ch = 2 * max(py, h - py)

    canvas = pygame.Surface((cw, ch), pygame.SRCALPHA)
    canvas.blit(img, (cw // 2 - px, ch // 2 - py))

    return canvas


left = load_hand("images/sec_hand.png", SEC_PIVOT, "bl")
right = load_hand("images/min_hand.png", MIN_PIVOT, "br")

running = True
x = time_angle()
clock = pygame.time.Clock()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            running = False

    x.update()

    sec_angle = SEC_BASE - x.s_angle
    min_angle = MIN_BASE - x.m_angle

    screen.blit(main, (0, 0))

    rotated_left = pygame.transform.rotate(left, sec_angle)
    rotated_right = pygame.transform.rotate(right, min_angle)

    screen.blit(rotated_left, rotated_left.get_rect(center=center))
    screen.blit(rotated_right, rotated_right.get_rect(center=center))

    pygame.draw.circle(screen, (200, 100, 200), center, 10)

    pygame.display.flip()
    clock.tick(30)

pygame.quit()