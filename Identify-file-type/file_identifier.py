# מגלה מה סוג הקובץ לפי התוכן שלו, ולא לפי הסיומת
class FileIdentifier:
    def __init__(self, path):
        with open(path, "rb") as file:
            self.data = file.read()

    def identify(self):
        if self.data[0:2] == b"BM":
            return "BMP"

        if self.data[0:2] == b"MZ":
            # במקום 0x3C כתוב איפה בקובץ מתחיל החלק שנקרא PE
            pe = int.from_bytes(self.data[0x3C:0x3C + 4], "little")
            if self.data[pe:pe + 4] == b"PE\0\0":
                # השדה Characteristics נמצא 22 בתים אחרי תחילת PE
                characteristics = int.from_bytes(self.data[pe + 22:pe + 24], "little")
                # בודקים DLL קודם, כי גם ב-DLL הביט של EXE דולק
                if characteristics & 0x2000:
                    return "DLL"
                if characteristics & 0x0002:
                    return "EXE"

        return "Other file"
