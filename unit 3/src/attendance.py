class Attendance:
    def __init__(self, roll_number, total_classes=0, attended=0):
        self.roll_number = roll_number
        self.total_classes = total_classes
        self.attended = attended

    def record(self, present):
        self.total_classes += 1
        if present:
            self.attended += 1

    def percentage(self):
        if self.total_classes == 0:
            return 0.0
        return self.attended / self.total_classes * 100
