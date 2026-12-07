import pygame
import random, time
import json
import os

pygame.init()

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

SAFE_DISTANCE = 150

oil_time = 0
bump_time = 0
DURATION = 7000

left = -7
right = 7
boost_time = 0
shield_active = False
NITRO_DURATION = 5000


lanes = [90,200,310]

boost_types = ['nitro', 'shield', 'repair']

collisions = 0

DISTANCE = 0
FINISH = 1000

POWERUP_BONUS = 0

SETTINGS = {
  'sound': True,
  'car_color': 'blue',
  'difficulty': 'normal'
}

font = pygame.font.SysFont('Verdana', 60)
small_font = pygame.font.SysFont('Verdana', 20)
game_over = font.render('Game Over', True, BLACK)


background = pygame.image.load('images/road.png')
background = pygame.transform.scale(background, (SCREEN_WIDTH, SCREEN_HEIGHT))

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

def load_settings():
  global SETTINGS

  if os.path.exists('settings.json'):
    with open('settings.json', 'r') as file:
      SETTINGS = json.load(file)

def save_settings():
  with open('settings.json', 'w') as file:
    json.dump(SETTINGS, file, indent=4)

screen.fill(WHITE)
pygame.display.set_caption('Game')


def get_safe_lane():
  safe_lanes = []

  for lane in lanes:
    safe = True

    for spill in spills:
      if spill.rect.centerx == lane and spill.rect.top < SAFE_DISTANCE:
        safe = False

    for bump in speedbumps:
      if bump.rect.centerx == lane and bump.rect.top < SAFE_DISTANCE:
        safe = False

    for coin in coins:
      if coin.rect.centerx == lane and coin.rect.top < SAFE_DISTANCE:
        safe = False

    for enemy in enemies:
      if enemy.rect.centerx == lane and enemy.rect.top < SAFE_DISTANCE:
        safe = False
    
    for boost in boosts:
      if boost.rect.centerx == lane and boost.rect.top < SAFE_DISTANCE:
        safe = False

    if safe:
      safe_lanes.append(lane)

  if safe_lanes:
    return random.choice(safe_lanes)
  else:
    return None


def save_score(name, score, distance):
  results = []

  if os.path.exists('leaderboard.json'):
    with open('leaderboard.json','r') as file:
      results = json.load(file)

  results.append({
    'name': name,
    'score': score,
    'distance':int(distance)
  })

  results.sort(key=lambda x: x['score'], reverse = True)
  results = results[:10]

  with open('leaderboard.json', 'w') as file:
    json.dump(results, file, indent = 4)

def get_username():
  name = ''
  entering = True

  while entering:
    for event in pygame.event.get():
      if event.type == pygame.QUIT:
        pygame.quit()
        exit()

      if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_RETURN and name != '':
          entering = False
        elif event.key == pygame.K_BACKSPACE:
          name = name[:-1]
        elif len(name) < 15:
          if event.key >= pygame.K_a and event.key <= pygame.K_z:
            if pygame.key.get_mods() & (pygame.KMOD_SHIFT | pygame.KMOD_CAPS):
              name += chr(event.key).upper()
            else:
              name += chr(event.key)
          

    screen.fill(WHITE)
    title = small_font.render('Enter your name: ', True, BLACK)
    username = small_font.render(name, True, BLUE)

    screen.blit(title, (120,220))
    screen.blit(username, (180, 260))
    pygame.display.update()
    clock.tick(30)

  return name

def show_leaderboard():
  results = []

  if os.path.exists('leaderboard.json'):
    with open('leaderboard.json', 'r') as file:
      results = json.load(file)

  showing = True

  while showing:
    for event in pygame.event.get():
      if event.type == pygame.QUIT:
        showing = False
      if event.type == pygame.KEYDOWN:
        showing = False

    screen.fill(WHITE)

    title = font.render('Top 10', True, BLACK)
    screen.blit(title, (90,30))

    for i, result in enumerate(results):
      text = small_font.render(
        f"{i+1}. {result['name']} - {result['score']} - {result['distance']}m",
        True, BLACK
      )
      screen.blit(text, (20,120 + i*40))
    pygame.display.update()
    clock.tick(30)

def main_menu():
  buttons = {
    'Play': pygame.Rect(100,180,200,50),
    'Leaderboard': pygame.Rect(100,250,200,50),
    'Settings': pygame.Rect(100,320,200,50),
    'Quit': pygame.Rect(100,390,200,50)  
  }

  while True:
    for event in pygame.event.get():
      if event.type == pygame.QUIT:
        return 'Quit'
      if event.type == pygame.MOUSEBUTTONDOWN:
        for name, rect in buttons.items():
          if rect.collidepoint(event.pos):
            return name

    screen.fill(WHITE)

    title = font.render('Racer Game', True, BLACK)
    screen.blit(title,(35,70))

    for name, rect in buttons.items():
      pygame.draw.rect(screen, BLUE, rect)

      text = small_font.render(name, True, WHITE)
      text_rect = text.get_rect(center=rect.center)
      screen.blit(text, text_rect)
    pygame.display.update()
    clock.tick(30)

def settings_screen():
  while True:
    for event in pygame.event.get():
      if event.type == pygame.QUIT:
        return
      if event.type == pygame.MOUSEBUTTONDOWN:
        SETTINGS['sound'] = not SETTINGS['sound']
        save_settings()
      if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_ESCAPE:
          return
        elif event.key == pygame.K_r:
          SETTINGS['car_color'] = 'red'
          P1.image = pygame.image.load('images/Player_r.png')
          P1.image = pygame.transform.scale(P1.image, (70,100))
          save_settings()
        elif event.key == pygame.K_b:
          SETTINGS['car_color'] = 'blue'
          P1.image = pygame.image.load('images/Player_b.png')
          P1.image = pygame.transform.scale(P1.image, (70,100))
          save_settings()
        elif event.key == pygame.K_g:
          SETTINGS['car_color'] = 'green'
          P1.image = pygame.image.load('images/Player_g.png')
          P1.image = pygame.transform.scale(P1.image, (70,100))
          save_settings()
        elif event.key == pygame.K_1:
          SETTINGS['difficulty'] = 'easy'
          save_settings()
        elif event.key == pygame.K_2:
          SETTINGS['difficulty'] = 'normal'
          save_settings()
        elif event.key == pygame.K_3:
          SETTINGS['difficulty'] = 'hard'
          save_settings()

    screen.fill(WHITE)
    title = font.render('Settings', True, BLACK)
    screen.blit(title,(70,70))

    status = 'ON' if SETTINGS['sound'] else 'OFF'
    sound = small_font.render(f'Sound: {status}', True, BLACK)
    screen.blit(sound, (100,200))

    color = small_font.render(f"Car color: {SETTINGS['car_color']}",True,BLACK)
    screen.blit(color, (100,260))

    difficulty = small_font.render(f"Difficulty: {SETTINGS['difficulty']}",True, BLACK)
    screen.blit(difficulty,(100,320))


    pygame.display.update()
    clock.tick(30)

def game_over_screen():
  buttons = {
    'Retry' : pygame.Rect(100,350,200,50),
    'Main Menu': pygame.Rect(100,420,200,50)
  }
  while True:
    for event in pygame.event.get():
      if event.type == pygame.QUIT:
        return 'Quit'
      if event.type == pygame.MOUSEBUTTONDOWN:
        for name, rect in buttons.items():
          if rect.collidepoint(event.pos):
            return name
    screen.fill(WHITE)
    if DISTANCE >= FINISH:
      title = font.render('WELL DONE!', True, GREEN)
    else:
      title = font.render('GAME OVER', True, RED)
    screen.blit(title,(30,100))
    
    score_text = small_font.render(f'Score: {SCORE}', True, BLACK)
    screen.blit(score_text, (130, 210))

    distance_text = small_font.render(f'Distance: {int(DISTANCE)}', True, BLACK)
    screen.blit(distance_text, (130,250))

    coins_text = small_font.render(f'Coins: {COINS}',True, BLACK)
    screen.blit(coins_text, (130,290))

    for name, rect in buttons.items():
      pygame.draw.rect(screen, BLUE, rect)
      text = small_font.render(name, True, BLACK)
      text_rect = text.get_rect(center = rect.center)
      screen.blit(text, text_rect)

    pygame.display.update()
    clock.tick()
# -------classes
class Enemy(pygame.sprite.Sprite):
  def __init__(self,lane):
    super().__init__()
    self.image = pygame.image.load('images/Enemy.png')
    self.image = pygame.transform.scale(self.image, (80,110))
    self.rect = self.image.get_rect()
    self.rect.center = (lane, 0)

  def move(self):
    self.rect.move_ip(0,ENEMY_SPEED)
    if (self.rect.top > 600):
      lane = get_safe_lane()
      if lane is not None:
        self.rect.center = (lane,0)
      else:
        self.rect.top = SCREEN_HEIGHT + 110


class Player(pygame.sprite.Sprite):
  def __init__(self):
    super().__init__()
    if SETTINGS['car_color'] == 'red':
      image_path = 'images/Player_r.png'
    elif SETTINGS['car_color'] == 'blue':
      image_path = 'images/Player_b.png'
    elif SETTINGS['car_color'] == 'green':
      image_path = 'images/Player_g.png'
    self.image = pygame.image.load(image_path)
    self.image = pygame.transform.scale(self.image, (70,100))
    self.rect = self.image.get_rect()
    self.rect.center = (160, 520)

  def move(self):
    pressed_keys = pygame.key.get_pressed()

    if self.rect.left > 35:
      if pressed_keys[pygame.K_LEFT]:
        self.rect.move_ip(left,0)
    if self.rect.right < 365:
      if pressed_keys[pygame.K_RIGHT]:
        self.rect.move_ip(right,0)


class Coins(pygame.sprite.Sprite):
  def __init__(self):
    super().__init__()
    coin_types = [
      ('images/coin_bronze.png',1),
      ('images/coin_silver.png',2),
      ('images/coin_gold.png',5)
    ]
    image_path, self.weight = random.choice(coin_types)

    self.image = pygame.image.load(image_path)
    self.image = pygame.transform.scale(self.image, (45,45))
    self.rect = self.image.get_rect()
    lane = get_safe_lane()
    if lane is None:
      self.kill()
      return
    self.rect.center = (lane, 0)

  def move(self):
    self.rect.move_ip(0, SPEED)

    if self.rect.top > SCREEN_HEIGHT:
      self.kill()
    

class Oil(pygame.sprite.Sprite):
  def __init__(self):
    super().__init__()
    self.image = pygame.image.load('images/oil.png')
    self.image = pygame.transform.scale(self.image, (55,55))
    self.rect = self.image.get_rect()
    lane = get_safe_lane()

    if lane is None:
      self.kill()
      return

    self.rect.center = (lane,0)

  def move(self):
    self.rect.move_ip(0, SPEED)

    if self.rect.top > SCREEN_HEIGHT:
      self.kill()

class SpeedBump(pygame.sprite.Sprite):
  def __init__(self):
    super().__init__()
    self.image = pygame.image.load('images/bump.png')
    self.image = pygame.transform.scale(self.image, (80,30))
    self.rect = self.image.get_rect()
    lane = get_safe_lane()

    if lane is None:
      self.kill()
      return
    
    self.rect.center = (lane, 0)

  def move(self):
    self.rect.move_ip(0, SPEED)

    if self.rect.top > SCREEN_HEIGHT:
      self.kill()


class Boost(pygame.sprite.Sprite):
  def __init__(self):
    super().__init__()
    self.image = pygame.image.load('images/Bonus.png')
    self.image = pygame.transform.scale(self.image, (45,45))
    self.rect = self.image.get_rect()
    self.mode = random.choice(boost_types)
    lane = get_safe_lane()

    if lane is None:
      self.kill()
      return

    self.rect.center = (lane,0)
  def move(self):
    self.rect.move_ip(0, SPEED)

    if self.rect.top > SCREEN_HEIGHT:
      self.kill()


load_settings()

if SETTINGS['difficulty'] == 'easy':
  SPEED = 4
  ENEMY_SPEED = 3
elif SETTINGS['difficulty'] == 'normal':
  SPEED = 5
  ENEMY_SPEED = 5
elif SETTINGS['difficulty'] == 'hard':
  SPEED = 7
  ENEMY_SPEED = 7
# sprites
P1 = Player()

lanes = [90,200,310]

enemies = pygame.sprite.Group()
coins = pygame.sprite.Group()
spills = pygame.sprite.Group()
speedbumps = pygame.sprite.Group()
boosts = pygame.sprite.Group()

all_sprites = pygame.sprite.Group()
all_sprites.add(P1)
all_sprites.add(enemies)

# custom event
ADD_COIN = pygame.USEREVENT + 1
pygame.time.set_timer(ADD_COIN, 3000)

ADD_SPILL = pygame.USEREVENT + 2
pygame.time.set_timer(ADD_SPILL, 11000)

ADD_BUMP = pygame.USEREVENT + 3
pygame.time.set_timer(ADD_BUMP, 15000)

ADD_ENEMY = pygame.USEREVENT + 4
if SETTINGS['difficulty'] == 'easy':
  enemy_spawn_time = 7000
elif SETTINGS['difficulty'] == 'normal':
  enemy_spawn_time = 6000
elif SETTINGS['difficulty'] == 'hard':
  enemy_spawn_time = 4000
pygame.time.set_timer(ADD_ENEMY, enemy_spawn_time)

ADD_BOOST = pygame.USEREVENT + 5
lifetime = 8000
pygame.time.set_timer(ADD_BOOST, lifetime)

active_boost = ''


menu = True

while menu:
  choice = main_menu()

  if choice == 'Quit':
    menu = False
  elif choice == 'Leaderboard':
    show_leaderboard()
  elif choice == 'Settings':
    settings_screen()
  elif choice == 'Play':
    menu = False

    if SETTINGS['difficulty'] == 'easy':
      SPEED = 4
      ENEMY_SPEED = 3
      enemy_spawn_time = 7000
    elif SETTINGS['difficulty'] == 'normal':
      SPEED = 5
      ENEMY_SPEED = 5
      enemy_spawn_time = 6000
    elif SETTINGS['difficulty'] == 'hard':
      SPEED = 7
      ENEMY_SPEED = 7
      enemy_spawn_time = 4000

    pygame.time.set_timer(ADD_ENEMY, enemy_spawn_time)

    username = get_username()
    running = True

  
    while running:
      for event in pygame.event.get():
        if event.type == ADD_COIN:
          coin = Coins()
          coins.add(coin)
          all_sprites.add(coin)

        if event.type == ADD_SPILL:
          spill = Oil()
          spills.add(spill)
          all_sprites.add(spill)

        if event.type == ADD_BUMP:
          bump = SpeedBump()
          speedbumps.add(bump)
          all_sprites.add(bump)

        if event.type == ADD_ENEMY:
          lane = get_safe_lane()
          if lane is not None:
            enemy = Enemy(lane)
            enemies.add(enemy)
            all_sprites.add(enemy)

        if event.type == ADD_BOOST:
          boost = Boost()
          boosts.add(boost)
          all_sprites.add(boost)


        if event.type == pygame.QUIT:
          running = False

      DISTANCE += SPEED/60
      SCORE = COINS * 10 + int(DISTANCE) + POWERUP_BONUS
      if DISTANCE >= FINISH:
        save_score(username, SCORE, DISTANCE)
        running = False
        choice = game_over_screen()

        if choice == 'Retry':
          SCORE = 0
          COINS = 0
          DISTANCE = 0
          POWERUP_BONUS = 0
          collisions = 0

          if SETTINGS['difficulty'] == 'easy':
            SPEED = 4
            ENEMY_SPEED = 3
          elif SETTINGS['difficulty'] == 'normal':
            SPEED = 5
            ENEMY_SPEED = 5
          elif SETTINGS['difficulty'] == 'hard':
            SPEED = 7
            ENEMY_SPEED = 7
          N = 10
          if SETTINGS['difficulty'] == 'easy':
            enemy_spawn_time = 7000
          elif SETTINGS['difficulty'] == 'normal':
            enemy_spawn_time = 6000
          elif SETTINGS['difficulty'] == 'hard':
            enemy_spawn_time = 4000

          oil_time = 0
          bump_time = 0
          boost_time = 0
          shield_active = False
          active_boost = ''

          left = -7
          right = 7

          pygame.time.set_timer(ADD_COIN, 3000)
          pygame.time.set_timer(ADD_SPILL, 11000)
          pygame.time.set_timer(ADD_BUMP, 15000)
          pygame.time.set_timer(ADD_ENEMY, enemy_spawn_time)
          pygame.time.set_timer(ADD_BOOST, lifetime)

          enemies.empty()
          coins.empty()
          spills.empty()
          speedbumps.empty()
          boosts.empty()
          all_sprites.empty()

          P1 = Player()
          all_sprites.add(P1)

          running = True
          
        elif choice == 'Main Menu':
          running = False
          menu = True
        elif choice == 'Quit':
          running = False
          menu = False
          pygame.quit()
          exit()
        continue
        

      

      screen.blit(background, (0,0))

      scores = small_font.render(str(SCORE), True, BLACK)
      screen.blit(scores, (10,10))

      count = small_font.render(str(COINS), True, GREEN)
      screen.blit(count, (350,10))

      distance_text = small_font.render(f'Distance: {int(DISTANCE)} m', True,BLACK)
      screen.blit(distance_text, (10,40))

      remaining = max(0, FINISH - int(DISTANCE))
      remaining_text = small_font.render(f'Remaining: {remaining} m', True, BLACK)
      screen.blit(remaining_text, (10,65))

      if boost_time != 0:
          remaining_time = (NITRO_DURATION - (pygame.time.get_ticks() - boost_time)) // 1000
      
          if remaining_time <= 0:
            boost_time = 0
            active_boost = ''
      if boost_time != 0:
        p = small_font.render(f'Nitro: {remaining_time}s', True, BLACK)
        screen.blit(p, (170,40))
      elif shield_active:
        p = small_font.render('Shield: active',True, BLACK)
        screen.blit(p, (170,40))

      # moving sprites
      for entity in all_sprites:
        screen.blit(entity.image, entity.rect)
        entity.move()

      collided_enemy = pygame.sprite.spritecollideany(P1, enemies)
      if collided_enemy:
          if shield_active:
            shield_active = False
            active_boost = ''
            collided_enemy.kill()
          else:
            for entity in all_sprites:
              entity.kill()
              
            save_score(username, SCORE, DISTANCE)
            running = False
            choice = game_over_screen()
            if choice == 'Retry':
              SCORE = 0
              COINS = 0
              DISTANCE = 0
              POWERUP_BONUS = 0
              collisions = 0

              if SETTINGS['difficulty'] == 'easy':
                SPEED = 4
                ENEMY_SPEED = 3
              elif SETTINGS['difficulty'] == 'normal':
                SPEED = 5
                ENEMY_SPEED = 5
              elif SETTINGS['difficulty'] == 'hard':
                SPEED = 7
                ENEMY_SPEED = 7
                        
              N = 10
              if SETTINGS['difficulty'] == 'easy':
                enemy_spawn_time = 7000
              elif SETTINGS['difficulty'] == 'normal':
                enemy_spawn_time = 6000
              elif SETTINGS['difficulty'] == 'hard':
                enemy_spawn_time = 4000

              oil_time = 0
              bump_time = 0
              boost_time = 0
              shield_active = False
              active_boost = ''

              left = -7
              right = 7

              pygame.time.set_timer(ADD_COIN, 3000)
              pygame.time.set_timer(ADD_SPILL, 11000)
              pygame.time.set_timer(ADD_BUMP, 15000)
              pygame.time.set_timer(ADD_ENEMY, enemy_spawn_time)
              pygame.time.set_timer(ADD_BOOST, lifetime)

              enemies.empty()
              coins.empty()
              spills.empty()
              speedbumps.empty()
              boosts.empty()
              all_sprites.empty()

              P1 = Player()
              all_sprites.add(P1)

              running = True
              
            elif choice == 'Main Menu':
              running = False
              menu = True
            elif choice == 'Quit':
              running = False
              menu = False
              pygame.quit()
              exit()

            continue

      # check collision
      collided_coin = pygame.sprite.spritecollideany(P1, coins)

      if collided_coin:
        COINS += collided_coin.weight
        collided_coin.kill()

      if COINS >= N:
        ENEMY_SPEED += 1
        N += 10
        enemy_spawn_time = max(1000, enemy_spawn_time - 500)
        pygame.time.set_timer(ADD_ENEMY, enemy_spawn_time)

        
      oil_spilled = pygame.sprite.spritecollideany(P1, spills)

      if oil_spilled:
        if oil_time == 0:
          oil_time = pygame.time.get_ticks()
        oil_spilled.kill()

      bump_hit = pygame.sprite.spritecollideany(P1, speedbumps)

      if bump_hit:
        if bump_time == 0:
          bump_time = pygame.time.get_ticks()
        bump_hit.kill()

      # check oil time
      if oil_time != 0:
        if pygame.time.get_ticks() - oil_time >= DURATION:
          oil_time = 0

      # check bump time
      if bump_time != 0:
        if pygame.time.get_ticks() - bump_time >= DURATION:
          bump_time = 0

      

      # player speed
      if oil_time != 0 or bump_time != 0:
        left = -3
        right = 3
      elif boost_time != 0:
        left = -11
        right = 11
      else:
        left = -7
        right = 7

      collided_boost = pygame.sprite.spritecollideany(P1, boosts)

      if collided_boost and boost_time == 0 and not shield_active:
        POWERUP_BONUS += 50
        active_boost = collided_boost.mode

        if collided_boost.mode == 'nitro':
          boost_time = pygame.time.get_ticks()
        
        elif collided_boost.mode == 'shield':
          shield_active = True

        elif collided_boost.mode == 'repair':
          if len(spills) > 0:
            spills.sprites()[0].kill()
            active_boost = ''
          elif len(speedbumps) > 0:
            speedbumps.sprites()[0].kill()
            active_boost = ''

        collided_boost.kill()

      pygame.display.update()
      clock.tick(60)



