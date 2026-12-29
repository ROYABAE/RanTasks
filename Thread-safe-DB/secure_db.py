import threading

from db import DB


# המחלקה הזו רק מחליטה מי נכנס ומתי. את העבודה עצמה עושה DB.
class SecureDB:
    def __init__(self, path):
        self.db = DB(path)
        # 10 כרטיסי כניסה. קורא לוקח כרטיס אחד, כותב לוקח את כולם.
        self.tickets = threading.Semaphore(10)
        # רק כותב אחד אוסף כרטיסים, אחרת שני כותבים ייתקעו עם 5 כל אחד
        self.write_lock = threading.Lock()

    def Read(self, key):
        with self.tickets:
            return self.db.Read(key)

    # מריצה פעולה שמשנה את הנתונים, כשאף אחד אחר לא בפנים
    def change(self, action, args):
        with self.write_lock:
            for i in range(10):
                self.tickets.acquire()
            try:
                action(*args)
            finally:
                self.tickets.release(10)

    def Write(self, key, value):
        self.change(self.db.Write, (key, value))

    def Update(self, key, value):
        self.change(self.db.Update, (key, value))

    def Delete(self, key):
        self.change(self.db.Delete, (key,))
