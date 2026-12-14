class School:
    def school_name(self):
        print("ABC High School")

class Student1(School):
    def role1(self):
        print("Student 1 is in the Debate Club.")

class Student2(School):
    def role2(self):
        print("Student 2 is in the Coding Club.")

class Monitor(Student1, Student2):
    def duty(self):
        print("Monitor manages the class.")

class_monitor = Monitor()

class_monitor.school_name()  
class_monitor.role1()        
class_monitor.role2()        
class_monitor.duty()         
