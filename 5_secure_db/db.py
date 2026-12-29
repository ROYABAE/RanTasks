import os
import pickle


# המחלקה הזו רק שומרת נתונים בקובץ. היא לא יודעת כלום על threads.
class DB:
    NOT_FOUND = "not found"

    def __init__(self, path):
        self.path = path
        self.data = {}

        # אם הקובץ כבר קיים, טוענים ממנו את הנתונים
        if os.path.exists(self.path):
            file = open(self.path, "rb")
            self.data = pickle.load(file)
            file.close()

    def save(self):
        file = open(self.path, "wb")
        pickle.dump(self.data, file)
        file.close()

    def Read(self, key):
        if key in self.data:
            return self.data[key]
        return DB.NOT_FOUND

    # מוסיפה מפתח חדש. אם המפתח כבר קיים, לא קורה כלום.
    def Write(self, key, value):
        if key not in self.data:
            self.data[key] = value
            self.save()

    # משנה מפתח קיים. אם המפתח לא קיים, לא קורה כלום.
    def Update(self, key, value):
        if key in self.data:
            self.data[key] = value
            self.save()

    def Delete(self, key):
        if key in self.data:
            del self.data[key]
            self.save()
