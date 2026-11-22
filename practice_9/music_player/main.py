import pygame
from player import MusicPlayer

pygame.init()
screen = pygame.display.set_mode((600,400))
pygame.display.set_caption('Music Player')
font = pygame.font.SysFont('Arial',30)
small_font = pygame.font.SysFont('Arial', 20)
player = MusicPlayer()

running = True
bar_width = 400
bar_height = 10

while running:
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False
    if event.type == pygame.KEYDOWN:
      if event.key == pygame.K_p:
        player.play()
      elif event.key == pygame.K_s:
        player.stop()
      elif event.key == pygame.K_n:
        player.next()
      elif event.key == pygame.K_b:
        player.prev()
      elif event.key == pygame.K_q:
        running = False
  screen.fill((30,30,30))
  title = font.render('Music Player', True, (255,255,255))
  screen.blit(title,(200,50))
  track = small_font.render('Current_track: '+ player.get_cur_track(), True, (255,255,255))
  screen.blit(track,(150,150))

  position = player.get_position()
  duration = player.get_duration()

  pygame.draw.rect(screen,(100,100,100), (100,250,bar_width, bar_height))
  if duration > 0:
    progress = position/duration
    pygame.draw.rect(screen,(0,200,100),(100,250,int(400*progress),bar_height))

  pygame.display.flip()

pygame.quit()