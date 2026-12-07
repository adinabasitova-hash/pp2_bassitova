import psycopg2
from config import load_config

def connect():
  config = load_config()
  conn = psycopg2.connect(**config)
  return conn




def create_player(username):
   conn = connect()
   cur = conn.cursor()

   cur.execute(
      "INSERT INTO players (username) VALUES (%s) ON CONFLICT (username) DO NOTHING", (username,)
   )
   conn.commit()
   cur.close()
   conn.close()

def get_player_id(username):
   
   conn = connect()
   cur = conn.cursor()

   cur.execute('SELECT id FROM players WHERE username = %s', (username,))

   player_id = cur.fetchone()[0]

   cur.close()
   conn.close()

   return player_id

def save_result(username, score, level_reached):
   player_id = get_player_id(username) 
   conn = connect()
   cur = conn.cursor()

   cur.execute(
      "INSERT INTO game_sessions(player_id, score, level_reached) VALUES (%s, %s, %s)", (player_id, score, level_reached)
   )
   conn.commit()
   cur.close()
   conn.close()

def get_personal_best(username):
   player_id = get_player_id(username)
   
   conn = connect()
   cur = conn.cursor()

   cur.execute(
      "SELECT MAX(score) FROM game_sessions WHERE player_id = %s", (player_id,)
   )

   best_score = cur.fetchone()[0]
   cur.close()
   conn.close()
   return best_score

def get_leaderboard():
   conn = connect()
   cur = conn.cursor()

   cur.execute("""
    SELECT players.username, game_sessions.score,
    game_sessions.level_reached, game_sessions.played_at
    FROM game_sessions
    JOIN players ON players.id = game_sessions.player_id
    ORDER BY game_sessions.score DESC
    LIMIT 10
    """)
   results = cur.fetchall()

   cur.close()
   conn.close()

   return results


if __name__ == '__main__':
  create_player('TestPlayer')
  print('Player ID: ',get_player_id('TestPlayer'))
  save_result('TestPlayer',100,2)
  print('Personal best: ', get_personal_best('TestPlayer'))
  print('Leaderboard: ', get_leaderboard())