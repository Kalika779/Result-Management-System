import sqlite3

DB_PATH = "C:/Users/Pihu jain/Desktop/RMS/rms.db"

def create_db():
    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()
    cur.execute("""CREATE TABLE IF NOT EXISTS course( cid INTEGER PRIMARY KEY AUTOINCREMENT,name TEXT,duration TEXT,charges TEXT,description TEXT)""")
    con.commit()
    cur.execute("""CREATE TABLE IF NOT EXISTS student( roll INTEGER PRIMARY KEY AUTOINCREMENT,name TEXT,email TEXT,gender TEXT,dob TEXT,contact TEXT,admission TEXT,course TEXT,state TEXT,city TEXT,pin TEXT,address TEXT)""")
    con.commit()
    cur.execute("DROP TABLE IF EXISTS result")
    con.commit()

    cur.execute("""
CREATE TABLE result(
    rid INTEGER PRIMARY KEY AUTOINCREMENT,
    roll INTEGER,
    name TEXT,
    course TEXT,
    marks_ob TEXT,
    full_marks TEXT,
    per TEXT
)
""")
    con.commit()

    cur.execute("""CREATE TABLE IF NOT EXISTS employee2( id INTEGER PRIMARY KEY AUTOINCREMENT,f_name text,l_name text,contact text,email text,question text,answer text,password text)""")
    con.commit()

    con.close()

if __name__ == "__main__":
    create_db()
