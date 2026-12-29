# המחלקה הזו מגלה מה סוג הקובץ לפי התוכן שלו, ולא לפי הסיומת.


class FileIdentifier:

    def __init__(self, path):
        self.path = path

    def identify(self):
        # "rb" = קריאה של בתים (bytes) ולא של טקסט
        file = open(self.path, "rb")
        data = file.read()
        file.close()

        # קובץ BMP תמיד מתחיל באותיות BM
        if data[0:2] == b"BM":
            return "BMP"

        # קובץ EXE או DLL תמיד מתחיל באותיות MZ
        if data[0:2] == b"MZ":
            return self.exe_or_dll(data)

        return "Other file"

    def exe_or_dll(self, data):
        # במקום 0x3C כתוב באיזה מקום בקובץ מתחיל החלק שנקרא PE.
        # המספר שמור ב-4 בתים, ו-little אומר שהבית הקטן כתוב ראשון.
        pe_start = int.from_bytes(data[0x3C:0x3C + 4], "little")

        # בודקים שבאמת כתוב שם PE ואחריו שני אפסים
        if data[pe_start:pe_start + 4] != b"PE\0\0":
            return "Other file"

        # השדה Characteristics נמצא 22 בתים אחרי תחילת PE:
        # 4 בתים של החתימה + 18 בתים של שדות אחרים. הגודל שלו 2 בתים.
        place = pe_start + 22
        characteristics = int.from_bytes(data[place:place + 2], "little")

        # כל ביט ב-Characteristics הוא תשובה של כן או לא.
        # 0x0002 = האם אפשר להריץ את הקובץ, 0x2000 = האם זה DLL
        # בודקים DLL קודם, כי גם ב-DLL הביט של 0x0002 דולק.
        if characteristics & 0x2000:
            return "DLL"

        if characteristics & 0x0002:
            return "EXE"

        return "Other file"
