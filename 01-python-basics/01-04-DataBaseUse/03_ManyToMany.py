import sqlite3


connection = sqlite3.connect("rosterdb.sqlite")
connection.execute("PRAGMA foreign_keys = ON")

connection.executescript(
	"""
	CREATE TABLE IF NOT EXISTS User (
		id INTEGER PRIMARY KEY AUTOINCREMENT,
		name TEXT NOT NULL UNIQUE
	);

	CREATE TABLE IF NOT EXISTS Course (
		id INTEGER PRIMARY KEY AUTOINCREMENT,
		title TEXT NOT NULL UNIQUE
	);

	CREATE TABLE IF NOT EXISTS Member (
		user_id INTEGER NOT NULL,
		course_id INTEGER NOT NULL,
		PRIMARY KEY (user_id, course_id),
		FOREIGN KEY (user_id) REFERENCES User(id),
		FOREIGN KEY (course_id) REFERENCES Course(id)
	);
	"""
)

connection.commit()
connection.close()
