class student():
    school_name = "Digital School"

    def __init__(self, name, age, course):
        self.name = name
        self.age = age
        self.course = course


student1 = student("Alice", 15, "Python" )
student2 = student("Bob", 16, "Javascript" )

print(student1.course)
print(student2.course)
