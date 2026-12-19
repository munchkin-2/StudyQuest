import math #import math tools which gives squareroot
import sqlite3 
from datetime import date, timedelta #lenght of time for a day 
#loads date as before
DB_NAME = "studyquest.db"

#change these to adjust scoring
BASE_POINTS = {"low": 10, "medium": 20, "high":30 }
EARLY_BONUS_PER_DAY = 5
MAX_EARLY_BONUS = 15
STREAK_STEP = 0.1 
MAX_MULTIPLIER = 2.0 
DAILY_CAP = 200 
LEVEL_FACTOR = 50 #control levels 

def calculate_points(priority, deadline, streak, completed_on=None):
    """Points for completing one task. deadline is text like 2026-12-20."""
    priority = priority.lower()
    if priority not in BASE_POINTS:
       raise ValueError(f"Unknown priority: {priority}")
    if completed_on is None:
       completed_on = date.today()
    deadline_date = date.fromisoformat(deadline)

    #early bonus: 5 points per day early,capped at 15 
    days_early = max(0, (deadline_date - completed_on).days)
    early_bonus = min(days_early * EARLY_BONUS_PER_DAY, MAX_EARLY_BONUS) 

    #Streak multiplier: +0.1 per streak day, capped at 2.0
    multiplier = min(1.0 + STREAK_STEP * streak, MAX_MULTIPLIER)
    return int((BASE_POINTS[priority] + early_bonus) * multiplier) #Combine: (base points + early bonus) x multiplier

def points_earned_today(user_id, today=None):
    """Total points this user has already earned today."""
    if today is None:
       today = date.today()
    conn = sqlite3.connect(DB_NAME)
    row = conn.execute(
       "SELECT COALESCE(SUM(points), 0) FROM points_log WHERE user_id = ? AND date = ?",
        (user_id, today.isoformat()),
    ).fetchone()
    conn.close()
    return row[0]
#card 2 
#takes the smaller of the points earned and the room left so 45
#def takes the points as tasearn and makesure doesnt go above 200
def apply_daily_cap(points, user_id):
    """Trim the points so the user never goes over the daily cap."""
    remaining = DAILY_CAP - points_earned_today(user_id)
    return max(0, min(points,remaining))

#card 3 
def update_streak(last_active, streak, today=None):
    """Return the new streak. last_active is text like '2026-12-09', or None."""
    if today is None:
        today = date.today()
    if last_active is None:
        return 1
    last_date = date.fromisoformat(last_active)
    if last_date == today:
        return streak
    if last_date == today - timedelta(days=1):
        return streak + 1
    return 1

def calculate_level(points):
    """Level grows with the square root of points, so later levels take longer."""
    return int(math.sqrt(points/LEVEL_FACTOR))+1 #divides 50 then sqroot also roundsoff

#reverse formula for number of levels
def points_for_level(level):
    """Total points needed to reach a level."""
    return LEVEL_FACTOR * (level - 1) ** 2

def level_progress(points):
    """Returns level, points where the level starts, points for the next level,percent done."""
    level = calculate_level(points)
    start = points_for_level(level)
    end = points_for_level(level+1)
    percent = int((points-start)/(end-start)*100) #works how far the user is in the level
    return level,start,end,percent #sends everything back 

#level titles 
def get_title(level):
    if level >= 10:
        return "Master"
    if level >= 5:
        return "Scholar"
    return "Beginner"
        
#test block
#  #bad priority with a clear error instead of crashing stores in e
if __name__ == "__main__":
# Quick tests: these only run when you run this file directly
   print(calculate_points("High", "2026-12-20", 0, date(2026, 12, 10)))    # 45
   print(calculate_points("High", "2026-12-20", 3, date(2026, 12, 10)))    # 58
   print(calculate_points("Medium", "2026-12-20", 0, date(2026, 12, 20)))  # 20
   print(calculate_points("Low", "2026-12-20", 15, date(2026, 12, 20)))    # 20
   print(apply_daily_cap(45, 1))
   print(calculate_points("Medium", "2026-12-20", 0, date(2026, 12, 25)))  # 20
   try:                                                            
       calculate_points("Urgent", "2026-12-20", 0)
   except ValueError as e:
       print("Error caught:", e) 

       print(update_streak(None, 0, date(2026, 12, 10)))             # 1
       print(update_streak("2026-12-10", 4, date(2026, 12, 10)))     # 4
       print(update_streak("2026-12-09", 4, date(2026, 12, 10)))     # 5
       print(update_streak("2026-12-05", 4, date(2026, 12, 10)))     # 1
       print(calculate_level(0), calculate_level(49), calculate_level(50))       # 1 1 2
       print(calculate_level(200), calculate_level(800), calculate_level(4050))  # 3 5 10
       print(get_title(4), get_title(5), get_title(10))              # Beginner Scholar Master
       print(level_progress(125))                                    # (2, 50, 200, 50)


