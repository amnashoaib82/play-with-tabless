import sqlite3
import pandas as pd

conn = sqlite3.connect('mavericks.db')
cursor = conn.cursor()

team_df = pd.read_sql_query("SELECT * FROM Team;", conn)
print(team_df)

wins_df = pd.read_sql_query("SELECT * FROM Team WHERE wins > 20;", conn)
print(wins_df)

name_df = pd.read_sql_query("SELECT * FROM Team WHERE team_name LIKE 'M%';", conn)
print(name_df)

min_max_df = pd.read_sql_query("SELECT MIN(points_scored) AS MinPoints, MAX(points_scored) AS MaxPoints FROM Team;", conn)
print(min_max_df)

max_points_df = pd.read_sql_query("SELECT * FROM Team WHERE points_scored = (SELECT MAX(points_scored) FROM Team);", conn)
print(max_points_df)

min_points_df = pd.read_sql_query("SELECT * FROM Team WHERE points_scored = (SELECT MIN(points_scored) FROM Team);", conn)
print(min_points_df)

conn.close()
