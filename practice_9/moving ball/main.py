import pygame

pygame.init()

screen = pygame.display.set_mode((400,300))
pygame.display.set_caption('Moving Ball')

running = True
x = 30
y = 30
clock = pygame.time.Clock()

while running:
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False
    if event.type == pygame.KEYDOWN:
      if event.key == pygame.K_DOWN:
        if y + 20 <= 275:
            y += 20
      elif event.key == pygame.K_RIGHT:
        if x + 20 <= 375:
          x += 20
      elif event.key == pygame.K_UP:
        if y - 20 >= 25:
          y -= 20
      elif event.key == pygame.K_LEFT:
        if x - 20 >= 25:
          x -= 20
  screen.fill((255,255,255))
  color = (255,0,0)
  pygame.draw.circle(screen, color, (x, y), 25)

  pygame.display.flip()
  clock.tick(60)
pygame.quit()