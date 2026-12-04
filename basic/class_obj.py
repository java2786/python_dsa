class Student:
    def __init__(self, roll_no, name, subjects):
        self.roll_no = roll_no
        self.name = name
        self.subjects = subjects

    def percentage(self):
        return sum(self.subjects) / len(self.subjects)

    def max_score(self):
        return max(self.subjects)

    def min_score(self):
        return min(self.subjects)


s1 = Student(101, "Ansh", [85, 90, 75, 80])
s2 = Student(102, "Keshu", [90, 95, 100, 74])
s3 = s1

print(s1)
print(s2)
print(s3)

print("Name:", s3.name)
s3.name = "Rohit"
print("Name:", s3.name)

print("Name:", s1.name)

# print("Percentage:", s1.percentage())
# print("Maximum:", s1.max_score())
# print("Minimum:", s1.min_score())
# print()
# print("Percentage:", s2.percentage())
# print("Maximum:", s2.max_score())
# print("Minimum:", s2.min_score())


