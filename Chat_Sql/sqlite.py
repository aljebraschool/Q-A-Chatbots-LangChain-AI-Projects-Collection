import sqlite3

#connect to the database
conn = sqlite3.connect('student_database.db')

#create a cursor object to execute the sql queries
cursor = conn.cursor()

cursor.execute('DROP TABLE IF EXISTS student')

#create a table
table_info = """
CREATE TABLE student(
id INTEGER PRIMARY KEY AUTOINCREMENT,
name VARCHAR(255) NOT NULL,
age INTEGER,
class VARCHAR(255) NOT NULL,
section VARCHAR(255),
marks INTEGER NOT NULL
)
"""

#execute the sql query
cursor.execute(table_info)

#insert data in the table 
insert_data = """
INSERT INTO student(name, age, class, section, marks)
VALUES
('John', 20, '10th', 'A', 90),
('Jane', 21, '11th', 'B', 85),
('Jim', 22, '12th', 'C', 95),
('Jill', 23, '13th', 'D', 92),
('Jack', 24, '14th', 'E', 98),
('Jill', 25, '15th', 'F', 96),
('Jill', 26, '16th', 'G', 94),
('Jill', 27, '17th', 'H', 92),
('Jill', 28, '18th', 'I', 90),
('Jill', 29, '19th', 'J', 88),
('Jill', 30, '20th', 'K', 86),
('Jill', 31, '21st', 'L', 84),
('Jill', 32, '22nd', 'M', 82),
('Jill', 33, '23rd', 'N', 80),
('Jill', 34, '24th', 'O', 78)
"""

cursor.execute(insert_data)

#display the data in the table
print("The inserted records are: ")
records = cursor.execute('SELECT * FROM student')

for row in records:
    print(row)

#commit the changes
conn.commit()

#close the connection
conn.close()