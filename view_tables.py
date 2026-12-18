import sqlite3
import webbrowser
import os
import html

conn = sqlite3.connect("studyquest.db")
tables = [r[0] for r in conn.execute(
    "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'"
)]

page = "<html><body style='font-family:sans-serif'><h1>StudyQuest database</h1>"
for t in tables:
    cur = conn.execute(f"SELECT * FROM {t}")
    cols = [d[0] for d in cur.description]
    page += f"<h2>{t}</h2><table border='1' cellpadding='6' style='border-collapse:collapse'><tr>"
    page += "".join(f"<th>{html.escape(c)}</th>" for c in cols) + "</tr>"
    for row in cur.fetchall():
        page += "<tr>"
        for c, v in zip(cols, row):
            if t == "badges" and c == "image" and v:
                page += f"<td><img src='static/images/{v}' width='60'> {html.escape(v)}</td>"
            else:
                page += f"<td>{html.escape(str(v))}</td>"
        page += "</tr>"
    page += "</table>"
conn.close()

with open("db_preview.html", "w", encoding="utf-8") as f:
    f.write(page + "</body></html>")
webbrowser.open("file://" + os.path.abspath("db_preview.html"))