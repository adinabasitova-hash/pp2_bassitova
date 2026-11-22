import pygame
from mutagen.mp3 import MP3

class MusicPlayer:
  def __init__(self):
    pygame.mixer.init()

    self.playlist = [
      'music/track1.mp3',
      'music/track2.mp3',
      'music/track3.mp3'
    ]
    self.current_track = 0
  def play(self):
    pygame.mixer.music.load(self.playlist[self.current_track])
    pygame.mixer.music.play()
  def stop(self):
    pygame.mixer.music.stop()
  def next(self):
    self.current_track += 1
    if self.current_track >= len(self.playlist):
      self.current_track = 0
    self.play()
  def prev(self):
    self.current_track -= 1

    if self.current_track < 0:
      self.current_track = len(self.playlist) - 1

    self.play()
  def get_cur_track(self):
    return self.playlist[self.current_track].split('/')[-1]
  def get_position(self):
    return pygame.mixer.music.get_pos() // 1000
  def get_duration(self):
    audio = MP3(self.playlist[self.current_track])
    return int(audio.info.length)