from secure_db import SecureDB
from threading import Thread
import os

class TestSecureDB:
    def __init__(self, path):
        self.db = SecureDB(path)
        self.results = {} 

    def Write(self, start, end):
        print(f"Write from {start} to {end} threads")
        threads = []
        for key in range(ord(start), ord(end)+1):
            threads.append(Thread(target = self.db.Write, args = (key, chr(key))))
        for t in threads: t.start()
        for t in threads: t.join()

        for key in range(ord(start), ord(end)+1):
            print(f"key {key}, chr(key): {chr(key)} ==> value {self.db.Read(key)}\t", end="", flush=True)
        print()

    def Update(self, start, end):
        print("incing values from", start, "to", end)
        threads = []
        for key in range(ord(start), ord(end)+1):
            val = self.db.Read(key)
            if val == "not found":
                print(f"key {key} not found, cannot update")
                continue
            threads.append(Thread(target = self.db.Update, args = (key, chr(ord(val)+1))))
        for t in threads: t.start()
        for t in threads: t.join()

    def Delete(self, start, end):
        print("deleting keys from", start, "to", end)
        threads = []
        for key in range(ord(start), ord(end)+1):
            threads.append(Thread(target = self.db.Delete, args = (key, )))
        for t in threads: t.start()
        for t in threads: t.join()

    def __reader(self, key):
        self.results[key] = self.db.Read(key)

    def Read(self, start, end):
        how_many = ord(end) - ord(start) + 1
        print("NOT synchronized print!!!")
        threads = []
        for i in range(ord(start), ord(end) + 1):
            threads.append(Thread(target = self.__reader, args = (i,)))

        for t in threads: t.start()
        for t in threads: t.join()

        print("Reader threads finished:")
        for i in range(ord(start), ord(end) + 1):
            print(f"{chr(i)} ==> Value {self.results[i]}\t", end="", flush=True)
        print()


        


if __name__ == '__main__':
    path = os.path.join(os.path.dirname(__file__), "ran.pkl")
    test = TestSecureDB(path)

    test.Read('c', 'f') 
    test.Write('b', 'f')
    test.Read('a','f')
    test.Update('c', 'f') # fetch values of keys and increment 
    test.Read('a','f')
    test.Delete('c','d')
    test.Read('a','f')
