import pygame
import random, time

pygame.init()
pygame.mixer.init()

clock = pygame.time.Clock()

BLUE = (0,0,255)
RED = (255,0,0)
GREEN = (0,255,0)
BLACK = (0,0,0)
WHITE = (255,255,255)

SCREEN_WIDTH = 400
SCREEN_HEIGHT = 600
SPEED = 5
ENEMY_SPEED = 5
SCORE = 0
COINS = 0
N = 10

font = pygame.font.SysFont('Verdana', 60)
small_font = pygame.font.SysFont('Verdana', 20)
game_over = font.render('Game Over', True, BLACK)

background = pygame.image.load('road.png')
background = pygame.transform.scale(background, (SCREEN_WIDTH, SCREEN_HEIGHT))

crash_sound = pygame.mixer.Sound('honk.wav')
crash_sound.play()
pygame.time.delay(2000)

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
screen.fill(WHITE)
pygame.display.set_caption('Game')

# -------classes
class Enemy(pygame.sprite.Sprite):
  def __init__(self):
    super().__init__()
    self.image = pygame.image.load('Enemy.png')
    self.image = pygame.transform.scale(self.image, (80,110))
    self.rect = self.image.get_rect()
    self.rect.center = (random.randint(30, 370), 0)

  def move(self):
    global SCORE
    self.rect.move_ip(0,ENEMY_SPEED)
    if (self.rect.top > 600):
      SCORE += 1
      self.rect.top = 0
      self.rect.center = (random.randint(30,370), 0)


class Player(pygame.sprite.Sprite):
  def __init__(self):
    super().__init__()
    self.image = pygame.image.load('Player.png')
    self.image = pygame.transform.scale(self.image, (80,110))
    self.rect = self.image.get_rect()
    self.rect.center = (160, 520)

  def move(self):
    pressed_keys = pygame.key.get_pressed()

    if self.rect.left > 0:
      if pressed_keys[pygame.K_LEFT]:
        self.rect.move_ip(-5,0)
    if self.rect.right < SCREEN_WIDTH:
      if pressed_keys[pygame.K_RIGHT]:
        self.rect.move_ip(5,0)

class Coins(pygame.sprite.Sprite):
  def __init__(self):
    super().__init__()
    coin_types = [
      ('coin_bronze.png',1),
      ('coin_silver.png',2),
      ('coin_gold.png',5)
    ]
    image_path, self.weight = random.choice(coin_types)

    self.image = pygame.image.load(image_path)
    self.image = pygame.transform.scale(self.image, (45,45))
    self.rect = self.image.get_rect()
    self.rect.center = (random.randint(40, 360), 0)

  def move(self):
    self.rect.move_ip(0, SPEED)

    if self.rect.top > SCREEN_HEIGHT:
      self.kill()

# sprites
P1 = Player()
E1 = Enemy()
running = True

enemies = pygame.sprite.Group()
enemies.add(E1)
coins = pygame.sprite.Group()
all_sprites = pygame.sprite.Group()
all_sprites.add(P1)
all_sprites.add(E1)

#custom event

ADD_COIN = pygame.USEREVENT + 1
pygame.time.set_timer(ADD_COIN, 3000)


while running:
  for event in pygame.event.get():
    if event.type == ADD_COIN:
      coin = Coins()
      coins.add(coin)
      all_sprites.add(coin)
    
    if event.type == pygame.QUIT:
      running = False

  screen.blit(background, (0,0))
  scores = small_font.render(str(SCORE), True, BLACK)
  screen.blit(scores, (10,10))
  count = small_font.render(str(COINS), True, BLACK)
  screen.blit(count, (350,10))

  #moving sprites
  for entity in all_sprites:
    screen.blit(entity.image, entity.rect)
    entity.move()

  if pygame.sprite.spritecollideany(P1, enemies):
    print("COLLISION!")
    crash_sound.play()

    screen.fill(RED)
    screen.blit(game_over, (30,250))

    pygame.display.update()
    for entity in all_sprites:
      entity.kill()
    time.sleep(2)
    running = False

  # check collision 
  collided_coin = pygame.sprite.spritecollideany(P1, coins)

  if collided_coin:
    COINS += collided_coin.weight
    collided_coin.kill()
  if COINS >= N:
    ENEMY_SPEED += 1
    N += 10

  pygame.display.update()
  clock.tick(60)