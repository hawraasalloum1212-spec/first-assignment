import sqlite3

db = sqlite3.connect('database.db')
cursor = db.cursor()
cursor.execute('''CREATE TABLE IF NOT EXISTS student (stdid INTEGER PRIMARY KEY, stdname TEXT, stdage INTEGER)''')
cursor.execute('''CREATE TABLE IF NOT EXISTS registered_courses (stdid INTEGER, crseid INTEGER, PRIMARY KEY (stdid, crseid), FOREIGN KEY(stdid) REFERENCES student(stdid))''')
cursor.execute('''CREATE TABLE IF NOT EXISTS grades (stdid INTEGER, crseid INTEGER, grade REAL, PRIMARY KEY (stdid, crseid), FOREIGN KEY(stdid) REFERENCES student(stdid))''')


students = [
    (202524097, 'Hawraa', 19),
    (202524098, 'Lana', 18),
    (202524099, 'Daniel', 20)
]
cursor.executemany('INSERT OR IGNORE INTO student VALUES (?, ?, ?)', students)

courses = [
    (202524097, 350),
    (202524097, 340),
    (202524098, 210),
    (202524098, 230),
    (202524099, 421),
    (202524099, 450)
]
cursor.executemany('INSERT OR IGNORE INTO registered_courses VALUES (?, ?)', courses)

grades = [
    (202524097, 350, 95),
    (202524097, 340, 100),
    (202524098, 210, 78),
    (202524098, 230, 88),
    (202524099, 421, 90),
    (202524099, 450, 95)
]
cursor.executemany('INSERT OR IGNORE INTO grades VALUES (?, ?, ?)', grades)

db.commit()
cursor.execute('''SELECT stdid, crseid, grade FROM grades g1 WHERE grade = (SELECT MAX(grade) FROM grades g2 WHERE g2.stdid = g1.stdid)''')
print("Maximum grade for each student:")
for row in cursor.fetchall():
    print(f"Student ID: {row[0]}, Course ID: EECE {row[1]}, Grade: {row[2]}")


cursor.execute('''SELECT stdid, AVG(grade) as avg_grade FROM grades GROUP BY stdid''')

print("\nAverage grade for each student:")
for row in cursor.fetchall():
    print(f"Student ID: {row[0]}, Average Grade: {row[1]}")

db.close()