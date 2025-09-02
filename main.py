from school import Person, Teacher, Student, Course, Grades

teacher = Teacher(10000, "Idiomas", 2000)
teacher.email = "blue@mail.com"
teacher.name = "José"

student = Student("Karla", "1234567", "Activo")
student.name = "Luis"

course = Course(1, "Inglés", "Tener libro ingles 2", 6)

grade = Grades(1, 5, student, course)
grade.passedCourse()



#print(student.getBasicDetails())
#print(teacher.canRetire())