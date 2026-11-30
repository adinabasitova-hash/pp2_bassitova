import pygame
import random

pygame.init()

screen = pygame.display.set_mode((600,400))
clock = pygame.time.Clock()

x = 50
y = 50
running = True
LEVEL = 0
SCORE = 0
SPEED = 6
N = 3

#colors and snake segs
food_types = [
  ((255,0,0), 1), #red - 1 point
  ((255,255,0),2), #yellow - 2 points
  ((255,165,0),5) #orange - 5 points
]
snake_color = (50,200,50)

segments = [[50,50],[60,50],[70,50],[80,50]]

dir = 'r'


#loading funcs
def load_image(path):
  return pygame.image.load(path)

pygame.mixer.music.load('music.mp3')
pygame.mixer.music.play()

def load_sfx(path):
  return pygame.mixer.Sound(path)

wall = load_image('wall.png')

wall_rect = wall.get_rect(topleft=(200,200))

#GENERATING FOOD
def generate_food(segments, wall_rect):
  while True:
    x = random.randrange(10,590,10)
    y = random.randrange(10,390,10)

    food_rect = pygame.Rect(x,y, 9,9)

    if food_rect.colliderect(wall_rect):
      continue
    on_snake = False

    for segment in segments:
      segment_rect = pygame.Rect(segment[0], segment[1], 9,9)

      if food_rect.colliderect(segment_rect):
        on_snake = True
        break
    if not on_snake:
      return [x,y]


# initializing food lifetime
fruit = generate_food(segments, wall_rect)
fruit_color, weight = random.choice(food_types)

food_spawn_time = pygame.time.get_ticks()

FOOD_LIFETIME = 7000



#main loop
while running:
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False

    if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
      snake_color = (255,0,0)
      load_sfx('gc.wav').play()

#checking keydown
  klava = pygame.key.get_pressed()
  if klava[pygame.K_UP]:
    dir = 'u'
  elif klava[pygame.K_DOWN]:
    dir = 'd'
  elif klava[pygame.K_RIGHT]:
    dir = 'r'
  elif klava[pygame.K_LEFT]:
    dir = 'l'

  x = segments[-1][0]
  y = segments[-1][1]

#moving snake's head
  if dir == 'r':
    segments[-1][0] += 10
  if dir == 'l':
    segments[-1][0] -= 10
  if dir == 'u':
    segments[-1][1] -= 10
  if dir == 'd':    
    segments[-1][1] += 10

#ckecking borders
  if segments[-1][0] < 0 or segments[-1][0] + 9 > 600:
    running = False
  if segments[-1][1] < 0 or segments[-1][1] + 9 > 400:
    running = False
  snake_rect = pygame.Rect(segments[-1][0], segments[-1][1],9,9)

#wall collision
  if snake_rect.colliderect(wall_rect):
    running = False

#fruit eaten
  if segments[-1][0] == fruit[0] and segments[-1][1] == fruit[1]:
    SCORE += weight
    if SCORE >= N:
        LEVEL +=1
        SPEED += 2
        N += 3
    fruit = generate_food(segments, wall_rect)
    fruit_color, weight = random.choice(food_types)

    food_spawn_time = pygame.time.get_ticks()

  if pygame.time.get_ticks() - food_spawn_time >= FOOD_LIFETIME:
    fruit = generate_food(segments, wall_rect)
    fruit_color, weight = random.choice(food_types)

    food_spawn_time = pygame.time.get_ticks()

#moving the snake's body
  for i in range(0, len(segments)-1):
    segments[i][0] = segments[i+1][0]
    segments[i][1] = segments[i+1][1]

  segments[len(segments)-2][0] = x
  segments[len(segments)-2][1] = y

  screen.fill((255,255,255))

  screen.blit(wall, (200,200))

  # drawing snake itself
  for segment in segments:
    pygame.draw.rect(screen, snake_color, pygame.Rect(segment[0], segment[1], 9, 9))

  pygame.draw.rect(screen, fruit_color, pygame.Rect(fruit[0], fruit[1],9,9))

  font = pygame.font.SysFont('times new roman', 20)
  text = font.render('Score: ' + str(SCORE), True, (0,0,0))
  check = font.render('Level: '+str(LEVEL), True, (0,0,0))

  screen.blit(text, (200,20))
  screen.blit(check, (200,0))

  clock.tick(SPEED)
  pygame.display.flip()

pygame.quit()