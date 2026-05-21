class Student:
    def __init__(self, name, department, year, gpa):
        self.name = name
        self.department = department
        self.year = year
        self.gpa = gpa

    def introduce(self):
        return f"My name is {self.name}. I study {self.department}. I am in year {self.year}."

    def is_successful(self):
        return self.gpa >= 3.0


student1 = Student(
    name="Kaan",
    department="Artificial Intelligence and Data Engineering",
    year=1,
    gpa=3.5
)

print(student1.introduce())

if student1.is_successful():
    print("This student is academically successful.")
else:
    print("This student needs to improve their GPA.")
