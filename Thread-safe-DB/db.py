import os
import pickle


# המחלקה הזו רק שומרת נתונים בקובץ. היא לא יודעת כלום על threads.
class DB:
    def __init__(self, path):
        self.path = path
        self.data = {}
        if os.path.exists(path):
            with open(path, "rb") as file:
                self.data = pickle.load(file)

    def save(self):
        with open(self.path, "wb") as file:
            pickle.dump(self.data, file)

    def Read(self, key):
        return self.data.get(key, "not found")

    # מוסיפה רק מפתח חדש
    def Write(self, key, value):
        if key not in self.data:
            self.data[key] = value
            self.save()

    # משנה רק מפתח קיים
    def Update(self, key, value):
        if key in self.data:
            self.data[key] = value
            self.save()

    def Delete(self, key):
        if key in self.data:
            del self.data[key]
            self.save()
