# In This Program I Will Create Classes For Students In A Cource:
class Students():
    def __init__(self,name,age,grade):
        self.name=name
        self.age=age
        self.grade=grade
    def get_student_info(self):
        print("Name:  "+self.name)
        print("Age:   "+str(self.age))
        print("Grade: "+self.grade,"\n")


def Highest_grade_function(Highest_grade,a_student_grade):
    if Highest_grade == a_student_grade:
        return True
    elif Highest_grade == "A+" and (a_student_grade == "A" or a_student_grade == "B+" or a_student_grade == "B"  
        or a_student_grade == "C+" or a_student_grade == "C" or a_student_grade == "F"):
        # print("F1")
        return False
    elif Highest_grade == "A" and (a_student_grade == "B+" or a_student_grade == "B"  
        or a_student_grade == "C+" or a_student_grade == "C" or a_student_grade == "F"):
        # print("F2")
        return False
    elif Highest_grade == "B+" and (a_student_grade == "B"  
        or a_student_grade == "C+" or a_student_grade == "C" or a_student_grade == "F"):
        # print("F3")
        return False
    elif Highest_grade == "B" and ( a_student_grade == "C+" or a_student_grade == "C" or a_student_grade == "F"):
        # print("F4")
        return False
    elif Highest_grade == "C+" and (a_student_grade == "C" or a_student_grade == "F"):
        # print("F5")
        return False
    elif Highest_grade == "C" and (a_student_grade == "F"):
        # print("F6")
        return False
    elif Highest_grade == "F" :
        return True
    else:
        # print("F7")
        return True

class Cource():
    def __init__(self,name,Maximum_number_of_students):
        self.name=name
        self.Max_students=Maximum_number_of_students
        self.list_of_students=[]
    def add_students(self,student):
        if len(self.list_of_students)>=self.Max_students:
            print("No More Room Avialiable")
        else:
            self.list_of_students.append(student)
    def Heighest_grade(self):
        Highest_grade="F"
        for a_student in self.list_of_students:
            if Highest_grade_function(Highest_grade,a_student.grade):
                Highest_grade=a_student.grade
                Name_of_Highest_grade=a_student.name
            else:
                continue
        Highest_scorrer="The Highest Rank is scored by: "+Name_of_Highest_grade+" Who scored "+Highest_grade
        return Highest_scorrer
Student1=Students("Bhavya",15,"A+")
Student2=Students("Yash",150,"A")
Student3=Students("Maulik",25,"B+")
Student4=Students("Pranshu",10,"B")
Student1.get_student_info()
Student2.get_student_info()
Student3.get_student_info()
Student4.get_student_info()

Cource1=Cource("Computer science BSC",4)
Cource1.add_students(Student1)
Cource1.add_students(Student2)
Cource1.add_students(Student3)
Cource1.add_students(Student4)

print(Cource1.Heighest_grade())