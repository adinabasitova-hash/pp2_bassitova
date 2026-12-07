import pygame
import random
import json
import os
from db import create_player,save_result, get_player_id, get_personal_best, get_leaderboard

pygame.init()

screen = pygame.display.set_mode((600,400))
clock = pygame.time.Clock()

username = ''

x = 50
y = 50
running = True
LEVEL = 0
SCORE = 0
SPEED = 6
BASE_SPEED = 6
N = 3

BLACK = (0,0,0)
WHITE = (255,255,255)
RED = (255,0,0)
BLUE = (0,0,255)
GREEN = (50,200,50)
YELLOW = (255,255,0)
ORANGE = (255,165,0)
PURPLE = (60,0,100)

#colors and snake segs
food_types = [
  (RED, 1), #red - 1 point
  (YELLOW,2), #yellow - 2 points
  (ORANGE,5), #orange - 5 points
  (PURPLE, 0)
]


bonuses = [
  (BLUE,'speed'),
  (BLUE,'slow'),
  (BLUE,'shield')
]
segments = [[50,50],[60,50],[70,50],[80,50]]

dir = 'r'

SETTINGS = {
  'color': [50,200,50],
  'grid': False,
  'sound':False
}

#loading funcs
def load_image(path):
  return pygame.image.load(path)

pygame.mixer.music.load('assets/music.mp3')


def load_sfx(path):
  return pygame.mixer.Sound(path)

def load_settings():
  global SETTINGS 
  if os.path.exists('settings.json'):
    with open('settings.json', 'r') as file:
      SETTINGS = json.load(file)

def save_settings():
  global SETTINGS
  with open('settings.json', 'w') as file:
    json.dump(SETTINGS, file, indent=4)

#------------CONTROL FUNCTIONS
def enter_username():
  username = ''
  font =pygame.font.SysFont('times new roman', 30)

  entering = True

  while entering:
    for event in pygame.event.get():
      if event.type == pygame.QUIT:
        pygame.quit()
        exit()

      if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_RETURN and username !=  '':
          entering = False
        elif event.key == pygame.K_BACKSPACE:
          username = username[:-1]
        elif len(username) < 15:
          username += event.unicode

    screen.fill(WHITE)
    name = font.render(f'Enter your name: ' + username,True, BLACK)
    screen.blit(name, (100,170))

    pygame.display.flip()
    clock.tick(30)

  return username

def show_leaderboard():
  results = get_leaderboard()
  font = pygame.font.SysFont('times new roman', 22)

  showing = True
  back_rect = pygame.Rect(230,330,120,35)
  while showing:
    for event in pygame.event.get():
      if event.type == pygame.QUIT:
        pygame.quit()
        exit()
      if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_ESCAPE:
          showing = False
      if event.type == pygame.MOUSEBUTTONDOWN:
        if back_rect.collidepoint(event.pos):
          showing = False

    screen.fill(WHITE)
    title = font.render("LEADERBOARD", True, BLACK)
    screen.blit(title, (220,20))
    for i, result in enumerate(results):
      username, score, level, played_at = result
      date = played_at.strftime('%d.%m.%Y')
      text = font.render(f'{i+1}. {username} - Score: {score} - Level: {level} - {date}', True, BLACK)

      screen.blit(text, (50, 70 + i * 30))

    back = font.render('Press ESC to go back',True,BLACK)
    screen.blit(back, (180,370))
    pygame.draw.rect(screen, BLUE, back_rect)
    back = font.render('BACK', True, WHITE)
    screen.blit(back, (265,335))

    pygame.display.flip()
    clock.tick(30)
    
#-----MENU

def main_menu():
  font = pygame.font.SysFont('times new roman', 35)

  menu = True
  play_rect = pygame.Rect(250,110,100,40)
  leaderboard_rect = pygame.Rect(200,170,100,40)
  settings_rect = pygame.Rect(230,230,100,40)
  quit_rect = pygame.Rect(250,290,100,40)
  while menu:
    for event in pygame.event.get():
      if event.type == pygame.QUIT:
        pygame.quit()
        exit()
      if event.type == pygame.MOUSEBUTTONDOWN:
        if play_rect.collidepoint(event.pos):
          menu = False
        elif leaderboard_rect.collidepoint(event.pos):
          show_leaderboard()
        elif settings_rect.collidepoint(event.pos):
          settings_screen()
        elif quit_rect.collidepoint(event.pos):
          pygame.quit()
          exit()

    screen.fill(WHITE)

    title = font.render('SNAKE GAME', True, BLACK)
    play = font.render('PLAY', True, BLACK)
    leaderboard = font.render('LEADERBOARD',True, BLACK)
    settings = font.render('SETTINGS', True,BLACK)
    quit_game = font.render('QUIT', True, BLACK)

    screen.blit(title, (200,40))
    screen.blit(play, (250,110))
    screen.blit(leaderboard, (200,170))
    screen.blit(settings,(230,230))
    screen.blit(quit_game,(250,290))

    pygame.display.flip()
    clock.tick(30)


def settings_screen():
  global snake_color
  font = pygame.font.SysFont('time new roman',30)

  settings = True
  grid_rect = pygame.Rect(230,170,100,30)
  sound_rect = pygame.Rect(230,220,100,30)
  save_rect = pygame.Rect(200,300,200,40)
  while settings:
    for event in pygame.event.get():
      if event.type == pygame.QUIT:
        pygame.quit()
        exit()
      if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_ESCAPE:
          settings = False
        if event.key == pygame.K_r:
          SETTINGS['color'] = [255,0,0]
          snake_color = SETTINGS['color']
        elif event.key == pygame.K_b:
          SETTINGS['color'] = [0,0,255]
          snake_color = SETTINGS['color']
        elif event.key == pygame.K_g:
          SETTINGS['color'] = [50,200,50]
          snake_color = SETTINGS['color']
        
      if event.type == pygame.MOUSEBUTTONDOWN:
        if grid_rect.collidepoint(event.pos):
          SETTINGS['grid'] = not SETTINGS['grid']
        elif sound_rect.collidepoint(event.pos):
          SETTINGS['sound'] = not SETTINGS['sound']
        elif save_rect.collidepoint(event.pos):
          save_settings()
          settings = False

    screen.fill(WHITE)

    title = font.render('SETTINGS', True, BLACK)
    back = font.render('Press ESC to go back', True, BLACK)

    status = 'ON' if SETTINGS['grid'] else 'OFF'
    grid_text = font.render(f'Grid: {status}',True,BLACK)

    s_status = 'ON' if SETTINGS['sound'] else 'OFF'
    sound_text = font.render(f'Sound: {s_status}',True,BLACK)

    if SETTINGS['color'] == [50,200,50]:
      color_text = font.render('Color: green',True,BLACK)
      snake_color = SETTINGS['color']
    elif SETTINGS['color'] == [255,0,0]:
      color_text = font.render('Color: red',True,BLACK)
      snake_color = SETTINGS['color']
    else:
      color_text = font.render('Color: blue',True,BLACK)
      snake_color = SETTINGS['color']


    save_text = font.render('Save & Back', True, BLACK)


    screen.blit(title,(230,100))
    screen.blit(back, (150,350))
    screen.blit(grid_text, (230,170))
    screen.blit(sound_text, (230,220))
    screen.blit(save_text, (200,300))
    screen.blit(color_text, ((230,270)))

    pygame.display.flip()
    clock.tick(30)


def game_over_screen():
  font = pygame.font.SysFont('times new roman',30)
  small_font = pygame.font.SysFont('times new roman',20)
  game_over = True

  menu_rect = pygame.Rect(220,240,100,40)
  retry_rect = pygame.Rect(220,300,100,40)
  while game_over:
    for event in pygame.event.get():
      if event.type == pygame.QUIT:
        pygame.quit()
        exit()

      if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_ESCAPE:
          game_over = False
          main_menu()
          return 'menu'

      if event.type == pygame.MOUSEBUTTONDOWN:
        if menu_rect.collidepoint(event.pos):
          game_over = False
          main_menu()
          return 'retry'

        elif retry_rect.collidepoint(event.pos):
          game_over = False
          return 'retry'
        


    screen.fill(WHITE)
    title = font.render('GAME OVER',True, RED)
    score_text = small_font.render(f'Score: {SCORE}',True,BLACK)
    level_text = small_font.render(f'Level: {LEVEL}',True,BLACK)
    best_text = small_font.render(f'Personal Best: {personal_best}', True, BLACK)
    menu = font.render('MAIN MENU', True, BLACK)
    retry = font.render('RETRY', True, BLACK)

    screen.blit(title,(210,80))
    screen.blit(score_text, (230,140))
    screen.blit(level_text,(230,180))
    screen.blit(best_text, (230,220))
    screen.blit(menu, (220,260))
    screen.blit(retry, (220,320))


    pygame.display.flip()
    clock.tick(60)


wall = load_image('asseets/wall.png')

wall_rect = wall.get_rect(topleft=(200,200))
obstacles = []

#-+)+)++)+)+))++GENERATING FUNCTIONS
def generate_food(segments, wall_rect, obstacles):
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

    if on_snake:
      continue

    on_obstacle = False

    for obstacle in obstacles:
      obstacle_rect = pygame.Rect(obstacle[0], obstacle[1],9,9)

      if food_rect.colliderect(obstacle_rect):
        on_obstacle = True
        break
    if not on_obstacle:
      return [x,y]


    
def generate_boost(segments, wall_rect,obstacles):
  while True:
    x = random.randrange(10,590,10)
    y = random.randrange(10,390,10)

    boost_rect = pygame.Rect(x,y, 9,9)

    if boost_rect.colliderect(wall_rect):
      continue
    on_snake = False

    for segment in segments:
      segment_rect = pygame.Rect(segment[0], segment[1], 9,9)

      if boost_rect.colliderect(segment_rect):
        on_snake = True
        break

    if on_snake:
      continue

    on_obstacle = False

    for obstacle in obstacles:
      obstacle_rect = pygame.Rect(obstacle[0],obstacle[1],9,9)

      if boost_rect.colliderect(obstacle_rect):
        on_obstacle = True
        break
    if not on_obstacle:
      return [x,y]

def generate_obstacle(segments, existing_obstacles):

  while True:
    new_obstacles = []

    horizontal = random.choice([True, False])
    length = random.randint(3,6)

    if horizontal:
      x = random.randrange(10,600 - length * 10,10)
      y = random.randrange(10,390,10)
    else:
      x = random.randrange(10,590,10)
      y = random.randrange(10,400 - length * 10,10)

    for i in range(length):
      if horizontal:
        new_obstacles.append([x + i * 10, y])
      else:
        new_obstacles.append([x, y + i * 10])

    on_snake = False

    for new_obstacle in new_obstacles:
      new_obstacle_rect = pygame.Rect(new_obstacle[0], new_obstacle[1],9,9)

      if new_obstacle_rect.colliderect(wall_rect):
        on_snake = True
        break

      fruit_rect = pygame.Rect(fruit[0], fruit[1],9,9)

      if new_obstacle_rect.colliderect(fruit_rect):
        on_snake = True
        break

      bonus_rect = pygame.Rect(bonus[0], bonus[1],9,9)
      if new_obstacle_rect.colliderect(bonus_rect):
        on_snake = True
        break

      for old_obstacle in existing_obstacles:
        old_rect = pygame.Rect(old_obstacle[0], old_obstacle[1],9,9)

        if new_obstacle_rect.colliderect(old_rect):
          on_snake = True
          break
      if on_snake:
        break

      for segment in segments:
        segment_rect = pygame.Rect(segment[0], segment[1], 9,9)

        if new_obstacle_rect.colliderect(segment_rect):
          on_snake = True
          break
      if on_snake:
        break
    
    if not on_snake:
      return new_obstacles



# _+_+++_+_+_ FOOD AND BOOST VARIABLES
#food
fruit = generate_food(segments, wall_rect,obstacles)
fruit_color, weight = random.choice(food_types)

food_spawn_time = pygame.time.get_ticks()

FOOD_LIFETIME = 7000

#Bonuses

bonus = generate_boost(segments,wall_rect,obstacles)
bonus_color, bonus_type = random.choice(bonuses)

boost_spawn_time = pygame.time.get_ticks()
DURATION = 5000
LIFE = 8000
shield_active = False
speed_collected = 0
slow_collected = 0
bonus_active = True

SPEED = BASE_SPEED

load_settings()
snake_color = SETTINGS['color']
main_menu()

if SETTINGS['sound']:
    pygame.mixer.music.play(-1)
    
username = enter_username()
create_player(username)

personal_best = get_personal_best(username)


#MAIN LOOP
while running:
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False

    if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
      snake_color = RED
      load_sfx('gc.wav').play()

  if speed_collected != 0:
    if pygame.time.get_ticks() - speed_collected >= DURATION:
      SPEED = BASE_SPEED
      speed_collected = 0

  if slow_collected != 0:
    if pygame.time.get_ticks() - slow_collected >= DURATION:
      SPEED = BASE_SPEED
      slow_collected = 0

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
    if shield_active:
      segments[-1][0] = 170
      segments[-1][1] = 100
      snake_rect = pygame.Rect(segments[-1][0], segments[-1][1], 9, 9)
      shield_active = False
    else:
      save_result(username, SCORE, LEVEL)
      choice = game_over_screen()
      if choice == 'retry':
        segments = [[50,50],[60,50],[70,50],[80,50]]

        LEVEL = 0
        SCORE = 0
        SPEED = 6
        BASE_SPEED = 6
        N = 3

        dir = 'r'

        obstacles = []

        fruit = generate_food(segments, wall_rect, obstacles)
        fruit_color, weight = random.choice(food_types)
        food_spawn_time = pygame.time.get_ticks()

        bonus = generate_boost(segments, wall_rect, obstacles)
        bonus_color, bonus_type = random.choice(bonuses)

        boost_spawn_time = pygame.time.get_ticks()
        shield_active = False
        speed_collected = 0
        slow_collected = 0
        bonus_active = True


        continue
      else:
        running = False

      
  if segments[-1][1] < 0 or segments[-1][1] + 9 > 400:
    if shield_active:
      segments[-1][0] = 170
      segments[-1][1] = 100
      snake_rect = pygame.Rect(segments[-1][0], segments[-1][1], 9, 9)
      shield_active = False
    else:
      save_result(username, SCORE, LEVEL)
      choice = game_over_screen()
      if choice == 'retry':
        segments = [[50,50],[60,50],[70,50],[80,50]]

        LEVEL = 0
        SCORE = 0
        SPEED = 6
        BASE_SPEED = 6
        N = 3

        dir = 'r'

        obstacles = []

        fruit = generate_food(segments, wall_rect, obstacles)
        fruit_color, weight = random.choice(food_types)
        food_spawn_time = pygame.time.get_ticks()

        bonus = generate_boost(segments, wall_rect, obstacles)
        bonus_color, bonus_type = random.choice(bonuses)

        boost_spawn_time = pygame.time.get_ticks()
        shield_active = False
        speed_collected = 0
        slow_collected = 0
        bonus_active = True

        

        continue
      else:
        running =False

  snake_rect = pygame.Rect(segments[-1][0], segments[-1][1],9,9)

#wall collision
  if snake_rect.colliderect(wall_rect):
    if shield_active:
      segments[-1][0] = 170
      segments[-1][1] = 100
      snake_rect = pygame.Rect(segments[-1][0], segments[-1][1],9,9)
      shield_active = False
    else:  
      save_result(username, SCORE, LEVEL)
      choice = game_over_screen()
      if choice == 'retry':
        segments = [[50,50],[60,50],[70,50],[80,50]]

        LEVEL = 0
        SCORE = 0
        SPEED = 6
        BASE_SPEED = 6
        N = 3

        dir = 'r'

        obstacles = []

        fruit = generate_food(segments, wall_rect, obstacles)
        fruit_color, weight = random.choice(food_types)
        food_spawn_time = pygame.time.get_ticks()

        bonus = generate_boost(segments, wall_rect, obstacles)
        bonus_color, bonus_type = random.choice(bonuses)

        boost_spawn_time = pygame.time.get_ticks()
        shield_active = False
        speed_collected = 0
        slow_collected = 0
        bonus_active = True

        continue
      else:
        running =False

#self collision
  for segment in segments[:-1]:
    segment_rect = pygame.Rect(segment[0],segment[1],9,9)

    if snake_rect.colliderect(segment_rect):
      if shield_active:
        segments[-1][0] = 170
        segments[-1][1] = 100
        snake_rect = pygame.Rect(segments[-1][0], segments[-1][1],9,9)
        shield_active = False
      else:  
        save_result(username, SCORE, LEVEL)
        choice = game_over_screen()
        if choice == 'retry':
          segments = [[50,50],[60,50],[70,50],[80,50]]
  
          LEVEL = 0
          SCORE = 0
          SPEED = 6
          BASE_SPEED = 6
          N = 3
  
          dir = 'r'
          obstacles = []
  
          fruit = generate_food(segments, wall_rect, obstacles)
          fruit_color, weight = random.choice(food_types)
          food_spawn_time = pygame.time.get_ticks()
  
          bonus = generate_boost(segments, wall_rect, obstacles)
          bonus_color, bonus_type = random.choice(bonuses)
  
          boost_spawn_time = pygame.time.get_ticks()
          shield_active = False
          speed_collected = 0
          slow_collected = 0
          bonus_active = True
  
          obstacles = []
  
          continue
        else:
          running =False

#obstacle collision
  for obstacle in obstacles:
    obstacle_rect = pygame.Rect(obstacle[0],obstacle[1],9,9)

    if snake_rect.colliderect(obstacle_rect):
      if shield_active:
        segments[-1][0] = 170
        segments[-1][1] = 100
        snake_rect = pygame.Rect(segments[-1][0], segments[-1][1], 9, 9)
        shield_active = False
        
      else:
        save_result(username, SCORE, LEVEL)
        choice = game_over_screen()
        if choice == 'retry':
          segments = [[50,50],[60,50],[70,50],[80,50]]
  
          LEVEL = 0
          SCORE = 0
          SPEED = 6
          BASE_SPEED = 6
          N = 3
  
          dir = 'r'
          obstacles = []
          fruit = generate_food(segments, wall_rect, obstacles)
          fruit_color, weight = random.choice(food_types)
          food_spawn_time = pygame.time.get_ticks()
  
          bonus = generate_boost(segments, wall_rect, obstacles)
          bonus_color, bonus_type = random.choice(bonuses)
  
          boost_spawn_time = pygame.time.get_ticks()
          shield_active = False
          speed_collected = 0
          slow_collected = 0
          bonus_active = True
  
          
  
          continue
        else:
          running = False

#fruit eaten
  grow = False
  poison = False
  if segments[-1][0] == fruit[0] and segments[-1][1] == fruit[1]:
    SCORE += weight
    if SCORE > personal_best:
      personal_best = SCORE
    if fruit_color == PURPLE:
      grow = False
      poison = True
    else:
      grow = True
    if SCORE >= N:
        LEVEL +=1
        BASE_SPEED += 2
        SPEED = BASE_SPEED
        N += 3
        if LEVEL >= 3:
          obstacles.extend(generate_obstacle(segments,obstacles))
    fruit = generate_food(segments, wall_rect,obstacles)
    fruit_color, weight = random.choice(food_types)

    food_spawn_time = pygame.time.get_ticks()

  if pygame.time.get_ticks() - food_spawn_time >= FOOD_LIFETIME:
    fruit = generate_food(segments, wall_rect,obstacles)
    fruit_color, weight = random.choice(food_types)

    food_spawn_time = pygame.time.get_ticks()

#BONUS TAKEN
  if bonus_active:

    if segments[-1][0] == bonus[0] and segments[-1][1] == bonus[1]:
          bonus_active = False
          boost_spawn_time = pygame.time.get_ticks()
          if bonus_type == 'speed':
            speed_collected = pygame.time.get_ticks()
            SPEED = BASE_SPEED
            SPEED += 4
          elif bonus_type == 'slow':
            slow_collected = pygame.time.get_ticks()
            SPEED = BASE_SPEED
            SPEED = max(1,SPEED -4)
          elif bonus_type == 'shield':
            shield_active = True 
          

  if pygame.time.get_ticks() - boost_spawn_time >= LIFE:
    bonus = generate_boost(segments,wall_rect,obstacles)
    bonus_color, bonus_type = random.choice(bonuses)
    bonus_active = True
    boost_spawn_time = pygame.time.get_ticks()

#moving the snake's body
  if poison:
    segments.pop(0)
    segments.pop(0)
    segments.pop(0)
  elif not grow:
    segments.pop(0)
      
  segments.insert(-1,[x,y])
  if len(segments) <= 1:
    save_result(username, SCORE, LEVEL)
    choice = game_over_screen()
    if choice == 'retry':
      segments = [[50,50],[60,50],[70,50],[80,50]]

      LEVEL = 0
      SCORE = 0
      SPEED = 6
      BASE_SPEED = 6
      N = 3

      dir = 'r'
      obstacles = []

      fruit = generate_food(segments, wall_rect, obstacles)
      fruit_color, weight = random.choice(food_types)
      food_spawn_time = pygame.time.get_ticks()

      bonus = generate_boost(segments, wall_rect, obstacles)
      bonus_color, bonus_type = random.choice(bonuses)

      boost_spawn_time = pygame.time.get_ticks()
      shield_active = False
      speed_collected = 0
      slow_collected = 0
      bonus_active = True

      

      continue
    else:
      running = False
    

  screen.fill(WHITE)
  if SETTINGS['grid']:
    for i in range(0,600,10):
      pygame.draw.line(screen,(220,220,220),(i,0),(i,400))

    for i in range(0,400,10):
      pygame.draw.line(screen,(220,220,200),(0,i),(600,i))

  screen.blit(wall, wall_rect)

  for obstacle in obstacles:
    pygame.draw.rect(screen, (107,107,107), (obstacle[0],obstacle[1],9,9))

  # drawing snake itself
  for segment in segments:
    pygame.draw.rect(screen, snake_color, pygame.Rect(segment[0], segment[1], 9, 9))

  pygame.draw.rect(screen, fruit_color, pygame.Rect(fruit[0], fruit[1],9,9))
  font = pygame.font.SysFont('times new roman', 20)
  small_font = pygame.font.SysFont('times new roman', 10)
  if bonus_active:
    pygame.draw.rect(screen, bonus_color, pygame.Rect(bonus[0], bonus[1], 9,9))

  if bonus_active:
    bonus_text = small_font.render(bonus_type.upper(), True, BLUE)
    bonus_rect = bonus_text.get_rect(
        center=(bonus[0] + 5, bonus[1] - 15)
    )
    screen.blit(bonus_text, bonus_rect)

  
  text = font.render('Score: ' + str(SCORE), True, BLACK)
  check = font.render('Level: '+str(LEVEL), True, BLACK)
  best = font.render('Personal best: ' + str(personal_best), True, BLACK )

  screen.blit(text, (200,20))
  screen.blit(check, (200,0))
  screen.blit(best, (200,40))

  clock.tick(SPEED)
  pygame.display.flip()
save_settings()
pygame.quit()