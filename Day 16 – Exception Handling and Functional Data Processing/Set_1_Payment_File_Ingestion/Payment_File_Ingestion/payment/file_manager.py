
class AuditFile:
    def __init__(self, filename):
        self.filename = filename
        self.file = None

    def __enter__(self):
        self.file = open(self.filename, "a", encoding="utf-8")
        return self

    def write(self, message):
        self.file.write(message + "\n")

    def __exit__(self, exc_type, exc_value, traceback):
        if self.file and not self.file.closed:
            self.file.close()
        return False
