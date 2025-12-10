#how to use child to access parent
# #python class 
# A class group together attributes ( things the objects has ie varaiables, the data about the object) and methods (what it can do ie the functions)
# call it under int constructor or create instance
#classes allow for structuring  data and functionality in an organized and reuseable manner.


#KEY POINTS 
# constructor (__init__): used to initialize the objects attribute.
# attributes: variables that store the objects state. 
#methods: functions that define the object behaviour
# inheritance: reusing code by inheriting methods/attributes fromm a parent class.
# parent class(super class): the class from which another class inherit
# child class(sub class): the class that inherit from another class 
# super(): a method that allows the child class to call mathods or attributes of the parent class.

# class myfirst:
#     def __init__(self):
#          self.age=100
#          self.state='delta'
#          self.name='kingsley'
#          self.functions()
         
#     def functions(self):
#          print(f'my name is {self.name} and i am {self.age} years old and i am from {self.state} state')
# myfirst()

# class mydetails:
#     def __init__(self,name,age):
#         self.name= name  #atrritbute ie variables
#         self.age = age   #atrritbute ie variables
#         self.location = "lagos" #atrritbute ie variables note that this attributes already has a value assigned to it (lagos) no need to add it in init.
#         self.details()  #mathod for you to see result you must call the method here this is the first step or there are other step to.

#     def details(self):
#         print(f'my name is {self.name}, i am {self.age} years old and my location is {self.location}')
# mydetails('kingsley', 100)


# class mydetails:
#     def __init__(self,name,age):
#         self.name= name
#         self.age = age   
#         self.location = "lagos" 
#         #self.details()  (method 2 no need to put it here)
#     def details(self):
#         print(f'my name is {self.name}, i am {self.age} years old and my location is {self.location}')
# #num1=mydetails('kingsley', 100)  #(make the clossing class a variable)  all these are called instance
# num2=mydetails('kings', 50) 

# #num1.details()  #the variable and the function  , you can do for multiple this is more useable
# num2.details() 

# Example 2 combining more than one methods (functions)

# import datetime

# class holiday:
#     def __init__(self):
#         self.day= 12
#         self.month= 'December'
#         self.year= 2025
#         self.time= '8:45am'
#         self.final()

#     #method1 
#     def det(self):
#         self.year = 2026  #note this year will show but if i comment it out then it will read the system year
#         new = f'Today date is {self.day}, {self.month}, {self.year} and the time is {self.time}'
#         return new
#     #method 2
#     def final(self):
#         #To get the current date and time from the datetime library we import
#         today = datetime.datetime.now()
#         self.day= today.day
#         self.month= today.month
#         self.year= today.year  #this will not read but the year in the det method
#         self.time= today.time()   
#         print(self.det())
# holiday()
  

# class holiday:
#     def __init__(self, day, time):
#         self.day= day
#         self.month= 'April'
#         self.year= 2025
#         self.time= time
#     #method 1
#     def det(self):
#         self.year= 2026
#         print(f'Today date is {self.day},{self.month},{self.year} and the time is {self.time}')
# d1 = holiday('Monday', '12:30')
# d1.det()

#year
 # today = datetime.datetime.now()
# import datetime
# class cars:
#     def __init__(self):
#         self.color = 'black'
#         self.brand='benz'
#         self.purchase()

#     def ride(self):
#         date = datetime.datetime.now()
#         self.date= date.year
#         ok=(f'i have {self.color} car and the brand is {self.brand} and i have been using it since {self.date}')
#         return ok
#     def purchase(self):
#         self.age= 20
#         print(f'{self.ride()},   i bought it when i was {self.age} years old')

# cars()

# class score:
#     def __init__(self):
#         self.name= input('Enter name: ')
#         self.classs =input('Enter class: ')
#         self.math_score= int(input('Enter maths score: '))
#         self.eng_score= int(input('Enter eng score: '))

#     def aver(self):
#         self.addsc=(self.math_score + self.eng_score)/2
#         return self.addsc
#     def final(self):
#         if self.aver() >=70:
#            ov = f'{self.name}, your average score is {self.aver()}'
#            return ov
#         else: 
#             vv= f'{self.name}, your average score is {self.aver()}'
#             return vv
#     def nextf(self):
#         if self.aver() >=70:
#            print(self.final())
#            print(f'congratulations {self.name}, you can now proceed to the next class')
           
#         else: 
#             print(self.final())
#             print(f'You fail {self.name}, you cannot proceed to the next class')


# X=score()
# X.nextf()

# class animaldet:
#     def __init__(self,breeds,color):
#         self.name='Dog'
#         self.color= color
#         self.food= 'Noodles and Bone'
#         self.breed= breeds
        
#     def det(self):
#         self.name= input('Enter name of animal: ')
#         return f'The name of my pet is {self.name}, the color is {self.color}'
    
#     def animal(self):
#         print(f'{self.det()} and favfood  is {self.food}, {self.breed}')
# one=animaldet('German','blue')
# two=animaldet('Eskimo','yellow')
# one.animal()
# two.animal()