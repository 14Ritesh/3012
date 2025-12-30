# class Student:
#     name = "Ritesh"   # data member

#     def info(self):           #member function
#         print("Hi hello hekp4code")

# obj = Student()             # object created
# obj.info()
# print(obj.name)



#CONSTRUCTOR===============================================
# class NewClass:
#     def __init__(self):         #constructor declaration (calls automatically)
#         print("constructor always execute first")
#     def show(self):             #member function inside of the class
#         print("welcome to class level programming")

# obj = NewClass()       #creating a object
# # print(obj)
# obj.show()
# obj1 = NewClass()




# class Hod:
#     def __init__(self):    #costructor
#         self.name = "ritesh kumar"
#         self.age = 22
#         self.empid = 1001
#     def info(self):          #instance method
#         print("my name is :", self.name )
#         print("my age is :", self.age )
#         print("my emp id is :", self.empid )
# obj = Hod()                 #object create
# obj.info()










# class Hod:
#     def __init__(self, name, age, rollno):    #costructor
#         self.name = name
#         self.age =age
#         self.rollno = rollno

#     def show(self):
#         print("my name is :", self.name )
#         print("my age is :", self.age )
#         print("my rollno is :", self.rollno )

# obj = Hod('Ritesh', 22, 41)
# obj.show()









# class New:
#     def __init__(self):
#         self.a = 10   #instance variable

# obj1 = New()
# obj2 = New()
# obj3 = New()
# obj1.a = 20
# print(obj1.a)
# print(obj2.a)
# print(obj3.a)






#DECLARING INSTNCE VARIABLE OUTSIDE A CLASS BY USING OBJECT========================
# class Student:
#     def __init__(self):          #constructor
#         self.s_name = "Ritesh"
#         self.s_rollno = 41                #declaring a instance var inside a constructor

#     def getdata(self):
#         self.s_mb = 28282828282     #declaring a instance var inside a class

# obj = Student()
# obj.getdata()
# obj.s_branch = "CS"                     #adding instance variable by using object
# print(obj.__dict__)
# print(obj.s_mb)












# class Student:
#     def __init__(self):          #constructor
#         self.s_name = "Ritesh"
#         self.s_rollno = 41                #declaring a instance var inside a constructor

#     def getdata(self):
#         self.s_mb = 28282828282     #declaring a instance var inside a class

# obj = Student()
# obj.getdata()
# del obj.s_mb
# obj.s_branch = "CS"                     #adding instance variable by using object
# print(obj.__dict__)













#one copy will be created and it is accessble for every object of the class

# class College:
#     collegename= "Modern College"                 #static variable (1 memory)
#     def __init__(self):
#         self.studentname = "prashant"              #instance varible (3 seprate memory)
    
# principal = College() # object creation
# teacher = College()
# accountant = College() 
# print("principal=", principal.collegename, "....", principal.studentname)
# print("teacher =", teacher.collegename, "....", teacher.studentname)
# print("accountant=", accountant.collegename, "....", accountant.studentname)
# College.collegename="HBD" # second way to add static variable
# principal.studentname="prashant jha"
# print("principal=", principal.collegename, "|", principal.studentname)
# print("teacher =", teacher.collegename, "|", teacher.studentname)
# print("accountant=", accountant.collegename, "|", accountant.studentname)











# class Student:
#     def __init__(self, name, rollno, mob):
#         self.name= name    # instance variable
#         self.rollno= rollno
#         self.mob = mob
 
#     def display(self): # instance method
#         print(self.name," ",self.rollno, " ",self.mob)
 
# stud = Student("prashant", 1001, 6464646464)
# stud.display()












# class Student:
#     # by using class name we can access static method
#     @staticmethod   #decorator
#     def get_personal_detail(firstname, lastname):
#         print("your personal detail= ", firstname, lastname)

#     @staticmethod
#     def contact_detail(mobileno, rollno):
#         print("your contact detail= ", mobileno, rollno)

# Student.get_personal_detail("ritesh", "kumar")
# Student.contact_detail(3897283923, 41)



















#SINGLE LEVEL INHERITANCE=======================================================
# class College:       #Parent Class
#     def college_name(self):
#         print("Modern College")

# class Student(College):
#     def student_info(self):
#         print("Name: Ritesh Kumar")
#         print("Branch:  ECE")

# obj = Student()
# obj.college_name()
# obj.student_info()
















#MULTILEVEL INHERITANCE==============================================================
# class College:       #Parent Class
#     def college_name(self):
#         print("Modern College")

# class Student(College):
#     def student_info(self):
#         print("Name: Ritesh Kumar")
#         print("Branch:  ECE")

# class Exam(Student):
#     def subject(self):
#         print("Subject1: Design Engineering")
#         print("Subject2: Math")
#         print("Subject3: C language")

# obj = Exam()
# obj.college_name()
# obj.student_info()
# obj.subject()









#MULTIPLE INHERITANCE==========================================================
# Parent class 1
# class SubjMarks:
#         math = int(input("Enter paper marks of Math: "))
#         DE = int(input("Enter paper marks of Design Engineering: "))
#         c = int(input("Enter paper marks of C Language: "))
#         english = int(input("Enter paper marks of English: "))

# # Parent class 2
# class PractMarks:
#         cpract = int(input("Enter practical marks of C Language: "))

# # Child class
# class Result(SubjMarks, PractMarks):

#     def total(self):
#         if (self.math >= 40 and self.DE >= 40 and
#             self.c >= 40 and self.english >= 40 and
#             self.cpract >= 40):
#             print("PASS")
#         else:
#             print("FAIL")

# # Object creation
# obj = Result()
# obj.total()













#AMBIGUITY ERROR=================================================
# class A:
#     def show(self):
#         print("Class A")

# class B:
#     def show(self):
#         print("Class B")

# class C(A, B):
#     pass

# obj = C()
# obj.show()












#POLYMORPHISM====================================================
# class Principal:
#     def role(self):
#         print("i am managing all activity of college")

# class Dean:
#     def role(self):
#         print('Dean = I am decision taking person')

# class Hod:
#     def role(self):
#         print("Hod= i have responsibility of teachers and students")

# class Faculty:
#     def role(self):
#         print("Faculty= i have to complete syllabus successfully")

# def func(obj):
#     obj.role()              #called func obj = 1:Dean
# campus = [Principal(), Dean(), Hod(), Faculty()]
# for obj in campus:          #obj = [0:Principal(), 1:Dean()]
#     func(obj)               #calling func


    












#if we trying to declare multiple methods with same name and different no. of arguments then python will only consider last method
#in python, method overloading is not possible
# class Arithmetic:
#     def add(self, a):
#         print(a)
#     def add(self, a, b):
#         print(a+b)
#     def add(self, a, b, c):
#         print(a+b+c)
# obj = Arithmetic()
# obj.add(10)
# obj.add(10,20)
# obj.add(1,2,3)



#we can handle above problem with default arguments
# class Arithmetic:
#     def add(self, a=None, b=None, c=None):
#         if a!=None and b!= None:
#             print(a+b)
#         elif a!=None and b!= None  and c!=None:
#             print(a+b+c)
#         else:
#             print("enter atleast two arguments")
# obj = Arithmetic()
# obj.add(10)
# obj.add(10,20)
# obj.add(1,2,3)










#CONSTRUCTOR OVERLOADING
#IF WE DEFINE MULTIPLE CONSTRUCTOR THEN AUTOMATICALLY THE LAST CONSTRUCTOR WILL CALL
# class Arithmetic:
#     def __init__(self):
#         print("there is no argument")
#     def __init__(self, a):
#         print("passing one argument")
#     def __init__(self, a, b):
#         print("passing two argument")
# obj = Arithmetic()
# obj = Arithmetic(10)
# obj = Arithmetic(2,2)










#OPERATOR OVERLOADING=============================
#OPERATOR OVERLOADING internally implemented by using magic method
# class Deposit:
#     def __init__(self, cash):
#         self.cash = cash

# d1 = Deposit(1000)                  #d1 will create seperate memory
# d2 = Deposit(2000)                  #d2 will create seperate memory
# print(d1+d2)








#magic method is avalable for every operator
#To overload any operator we have to override that method in our class
# class Deposit:
#     def __init__(self, cash):
#         self.cash = cash

#     def __add__(self, other):
#         return self.cash +  other.cash
# d1 = Deposit(1000)                  #d1 will create seperate memory
# d2 = Deposit(2000)                  #d2 will create seperate memory
# print(d1+d2)













#OVERRIDING=============================================================
# class rbi:
#     def homeloan_ROI(self):
#         print("home loan rate of interest = 7.5%")

#     def carloan(self):
#         print("car loan rate of interest = 8%")

# class Sbi(rbi):
#     def homeloan_ROI(self):
#         print("home loan rate of interest = 6.5%")

# obj = Sbi()
# obj.homeloan_ROI()
# obj.carloan()

        

#USING SUPER() METHOD WE CAN CALL PARENT CLASS ALSO
# class rbi:
#     def homeloan_ROI(self):
#         print("home loan rate of interest = 7.5%")

#     def carloan(self):
#         print("car loan rate of interest = 8%")

# class Sbi(rbi):
#     def homeloan_ROI(self):
#         print("home loan rate of interest = 6.5%")
#         super().homeloan_ROI()
# obj = Sbi()
# obj.homeloan_ROI()
# obj.carloan()











#CONSTRUCTOR OVERRIDING
# class father:
#     def __init__(self):
#         print("father: i am already at breakfast table")

# class Child(father):
#     def __init__(self):
#         print("child: i will be late for breakfast")
#         super().__init__()
# obj = Child()












#ABSTRACTION==============================================================
from abc import ABC, abstractmethod
class Help4code(ABC):           #abstract class
    @abstractmethod             #decorator
    def training(self):         #abstract method
        pass

    @abstractmethod
    def placement(self):
        pass

class Ashish(Help4code):
    def training(self):
        print("C, C++, java")
    def placement(self):
        print("Java placement")

class Ankush(Help4code):
    def training(self):
        print("Python | Django")
    def placement(self):
        print("Python placement students")

class Prashant(Help4code):
    def training(self):
        print("ML")
    def placement(self):
        print("Data Science placement")

obj1 = Ashish()
obj1.training()
obj1.placement()

obj2 = Ankush()
obj2.training()
obj2.placement()

obj3 = Prashant()
obj3.training()
obj3.placement()