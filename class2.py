#COMPLEX EXAMPLES USING CLASS SUCH AS LIST , DICTIONARY AND THE REST.
# class cbt:
#     def __init__(self,sub):
#         self.user1 ={'name':'joy','pin':0000, 'score':0}
#         self.user2 ={'name':'kola','pin':1234, 'score':0}
#         self.users={
#             'joy':self.user1,
#             'kola':self.user2
#         }
#         self.score= 0
#         self.subject= sub

#         #method1 (login)
#     def login(self):
#         self.username=input('Enter name: ')
#         self.pin= int(input('Enter pin: '))
#         if self.username in self.users and self.pin==self.users[self.username]['pin']:
#             print('WELCOME TO MY CBT APP')
#             oper = input('Enter subject: ')
#             if oper== self.subject:
#                 self.score += 10
#                 return self.score
#             else:
#                 return self.score
#         else:
#             print('wrong')
#             #method2
#     def result(self):
#         print(self.login())

# x=cbt('math')
# x.result()

#WORKING WITH CLASS CONSTRUCTOR
class firstclass:
    def __init__(self, firstname, lastname, level, x, y):
        self.firstname=firstname
        self.lastname=lastname
        self.level=level
        self.location='UK'
        self.x=x
        self.y=y

    def calc(self):
        return self.x + self.y
    def display(self):
        print(f'my name is {self.firstname}{self.lastname},i"m from {self.location} and my total score is {self.calc()}')

#######creating instance for the class            
one=firstclass('kingsley', "omah", '500', 30, 40)
#one.display()
print(one.calc())  #to print the particular value of calc() only no need to add self
        



       