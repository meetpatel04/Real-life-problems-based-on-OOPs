class grade:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
    def average(self):
        return sum(self.marks) / len(self.marks)
    
    def grade(self):
        avg = self.average()
        if avg >= 90:
            return "A"
        elif avg >= 75:
            return "B"
        elif avg >= 50:
            return "C"
s = grade("Smit", [75, 50, 80])
print(f"{s.name}'s Average: {s.average()}, grade: {s.grade()}")