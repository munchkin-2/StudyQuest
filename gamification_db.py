import sqlite3
conn = sqlite3.connect("studyquest.db")
cur = conn.cursor()

# the users table must exist first (run users_table.py before this file)
exists = cur.execute(
    "SELECT name FROM sqlite_master WHERE type='table' AND name='users'"
).fetchone()
if exists is None:
    print("Run users_table.py first: the users table does not exist yet.")
    conn.close()
    raise SystemExit

# TEMPORARY stub: delete this once the real tasks table is merged
cur.execute("""CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    title TEXT NOT NULL,
    priority TEXT NOT NULL,
    deadline TEXT NOT NULL,
    completed INTEGER DEFAULT 0,
    completed_at TEXT,
    FOREIGN KEY (user_id) REFERENCES users(id)
)""")

#add my columns to users
for col, definition in [
    ("points", "integer default 0"),
    ("level", "integer default 1"),
    ("streak", "integer default 0"),
    ("last_active_date", "text"),
]:
    try:
        cur.execute(f"alter table users add column {col} {definition}")
    except sqlite3.OperationalError:
        pass

cur.execute("""create table if not exists points_log (
    id integer primary key autoincrement,
    user_id integer not null,
    points integer not null,
    date text not null,
    foreign key (user_id) references users(id)
)""")
cur.execute("""create table if not exists badges (
    id integer primary key autoincrement,
    name text not null unique,
    description text not null
)""")
cur.execute("""create table if not exists user_badges (
    user_id integer not null,
    badge_id integer not null,
    date_earned text not null,
    primary key (user_id, badge_id),
    foreign key (user_id) references users(id),
    foreign key (badge_id) references badges(id)
)""")

# add image file column to badges
try:
    cur.execute("alter table badges add column image text")
except sqlite3.OperationalError:
    pass

#sample badges name,description,image file name
badges = [
    ("First Step", "Complete your first task", "first_step.png"),
    ("Task Master", "Complete 10 tasks", "task_master.png"),
    ("7-Day Streak", "Study 7 days in a row", "streak_7.png"),
    ("Early Bird", "Finish 5 tasks before their deadline", "early_bird.png"),
    ("Level 10", "Reach level 10", "level_10.png"),
    ("30-Day Streak", "Study 30 days in a row", "streak_30.png"),
]
cur.executemany(
    "insert or ignore into badges (name,description,image) values (?,?,?)",
    badges,
)
#fill in image for badge that dont have one
for name, description, image in badges:
    cur.execute("UPDATE badges SET image = ? WHERE name = ?", (image, name))

conn.commit()
conn.close()
print("Gamification tables ready.")
