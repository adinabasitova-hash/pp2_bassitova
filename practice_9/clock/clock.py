from datetime import datetime

def angle(now):
  second_angle = now.second * 6
  minute_angle = now.minute * 6 + now.second * 0.1
  return minute_angle, second_angle

class time_angle:
  def __init__(self):
    self.update()

  def update(self):
    self.now = datetime.now()
    self.m_angle, self.s_angle = angle(self.now)
  