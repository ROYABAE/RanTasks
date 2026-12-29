from file_identifier import FileIdentifier

path = input("Enter file path: ")
# אם הדביקו נתיב עם גרשיים מסביב, מורידים אותם
path = path.strip('"')

identifier = FileIdentifier(path)
print(identifier.identify())
