from file_identifier import FileIdentifier

path = input("Enter file path: ")

identifier = FileIdentifier(path)
print(identifier.identify())
