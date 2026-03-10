from course import Course
from student import Student

math = Course("Algebra I")
language = Course("Spanish I")
science = Course("Earth Science")
history = Course("U.S. History I")
phys_ed = Course("Physical Education I")
chinese = Course("Chinese I")
art = Course("Art I")


# TODO: Add two more courses of your choosing

test_student = Student("Jill", "Sample")
test_student.add_course(math)
test_student.add_course(language)
test_student.add_course(science)
test_student.add_course(history)

test_student2 = Student("Bill", "Sample")
test_student2.add_course(math)
test_student2.add_course(phys_ed)
test_student2.add_course(science)
test_student2.add_course(history)

# TODO Add a third test student and assign them four classes
test_student3 = Student("Lucy", "Sample")
test_student3.add_course(art)
test_student3.add_course(chinese)
test_student3.add_course(math)
test_student3.add_course(history)
# TODO Add all the test students to a list of your own creation
student_list = [test_student, test_student2, test_student3]

# TODO print student_list
for stu in student_list:
    print(stu)

# TODO iterate over each of the students in the list and print their names and course schedules.

    # Each iteration should:
        # print the student
print(Student)
"""
 for this part you may need to review the other skeleton code to:
    - see how to get items from a list
    - see if there is code (like a function) in that file you can call in this file
    - verify that running this file gets you the correct output with information from that file
  Also, review syntax of pulling items from a list from other activities 
"""