import sqlite3
from datetime import date

DB_NAME = "studyquest.db"

#changes number the file update
BASE_POINTS = {"LOW": 10, "MEDIUM": 20, "HIGH":30}
EARLY_BONUS_PER_DAY = 5
MAX_EARLY_BONUS = 15
STREAK_STEP = 0.1 
MAX_MULITPLIER = 2.0 
DAILY_CAP = 200 

def calculate_points(priority, deadline, streak, completed_on=None):
"""Points for completing one task. deadline is text like '2026-12-20."""
priority = priority.capitalize()
if priority not in BASE POINTS:
  raise ValueError(f"Unknown priority: {priority}")
if completed_on is None:
  completed_on = date.today()
  deadline_date = date.fromisosformat(deadline)

 #early bonus: 5 points per day early,capped at 15 
days_early = max(0, (deadline_date - completed_on).days)
early_bonus = min(days_early * EARLY_BONUS_PER_DAY, MAX_EARLY_BONUS) 

 #Streak multiplier: +0.1 per streak day, capped at 2.0
multiplier = min(1.0 + STREAK_STEP * streak, MAX_MULTIPLIER)

#Combine: (base points + early bonus) x multiplier
return int((BASE_POINTS[priority] + early_bonus) * multiplier)
def points_earned_today(user_id, today=None):
  """Total points this user has already earned today."""
  if today is None:
    today = date.today()
  conn = sqlite3.connect(DB_NAME)
  row = conn.execute(
    "SELECT COALESCE(SUM(points), 0 FROM points_log WHERE user_id = ? AND date = ?",
    (user_id, tody.isoformat()),
  ).fetchone()
conn.close()
return row[0]

#takes the smaller of the points earned and the room left so 45
#def takes the points as tasearn and makesure doesnt go above 200
def apply_daily_cap(points, user_id):
  """Trim the points so the user never goes over the daily cap."""
  remaining = DAILY_CAP - points_earned_today(user_id)
  return max(0, min(points,remaining))

#test block
if __name__ == "__main__":
    # Quick tests: these only run when you run this file directly
    print(calculate_points("High", "2026-12-20", 0, date(2026, 12, 10)))    # 45
    print(calculate_points("High", "2026-12-20", 3, date(2026, 12, 10)))    # 58
    print(calculate_points("Medium", "2026-12-20", 0, date(2026, 12, 20)))  # 20
    print(calculate_points("Low", "2026-12-20", 15, date(2026, 12, 20)))    # 20 (multiplier capped at 2.0)
    print(apply_daily_cap(45, 1))  


