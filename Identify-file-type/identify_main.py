from file_identifier import FileIdentifier

# strip מוריד גרשיים, אם הדביקו נתיב שיש סביבו גרשיים
path = input("Enter file path: ").strip('"')
print(FileIdentifier(path).identify())
