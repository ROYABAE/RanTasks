import threading

from db import DB

MAX_READERS = 10


# המחלקה הזו רק מחליטה מי נכנס ומתי. את העבודה עצמה עושה DB.
class SecureDB:

    def __init__(self, path):
        self.db = DB(path)

        # 10 כרטיסי כניסה. קורא לוקח כרטיס אחד, כותב לוקח את כולם.
        self.tickets = threading.Semaphore(MAX_READERS)

        # רק כותב אחד בכל פעם יכול לאסוף כרטיסים.
        # בלי זה, שני כותבים יכולים לקחת 5 כרטיסים כל אחד ולחכות לנצח.
        self.write_lock = threading.Lock()

    def start_write(self):
        self.write_lock.acquire()
        for i in range(MAX_READERS):
            self.tickets.acquire()

    def end_write(self):
        for i in range(MAX_READERS):
            self.tickets.release()
        self.write_lock.release()

    # finally = הקוד הזה ירוץ תמיד, גם אם הייתה שגיאה.
    # כך הנעילה תמיד משתחררת, ואף thread לא נתקע.

    def Read(self, key):
        self.tickets.acquire()
        try:
            return self.db.Read(key)
        finally:
            self.tickets.release()

    def Write(self, key, value):
        self.start_write()
        try:
            self.db.Write(key, value)
        finally:
            self.end_write()

    def Update(self, key, value):
        self.start_write()
        try:
            self.db.Update(key, value)
        finally:
            self.end_write()

    def Delete(self, key):
        self.start_write()
        try:
            self.db.Delete(key)
        finally:
            self.end_write()
