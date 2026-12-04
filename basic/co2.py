class Student:

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def percentage(self):
        return sum(self.marks) / len(self.marks)

    def max_score(self):
        return max(self.marks)

    def min_score(self):
        return min(self.marks)


s1 = Student("Ansh", [85, 90, 78, 95, 82])
print(s1)
# print("Name:", s1.name)
# print("Percentage:", s1.percentage())
# print("Maximum Score:", s1.max_score())
# print("Minimum Score:", s1.min_score())


class School:
    def __init__(self):
        self.name = "Abc School"
        self.students = []

    def addStudent(self, name, marks):
        s = Student(name, marks)
        self.students.append(s)

    def findTopper(self):
        s = None
        max = -1
        for student in self.students:
            if(student.percentage()>max):
                max = student.percentage()
                s = student
        return s 


mySchool = School()
print(mySchool.name)
print(mySchool.students)
mySchool.addStudent("Ansh", [55,65,75.85])
print(mySchool.students)
mySchool.addStudent("Keshu", [84,64,74.84])
print(mySchool.students)

stduent = mySchool.findTopper()
print(stduent.name)
