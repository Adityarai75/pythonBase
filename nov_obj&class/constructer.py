#class user:
#   def __init__(self):
#        print("hello from class")

#user_1 = user()

#user_1.name= "aditya"
#print(user_1)
#print(user_1.name)

class students:
    def __init__(self,user_id, user_name):
        self.id = user_id
        self.name=user_name
        self.followers=0
        self.following=0

    def follow(self,user):
        user.followers=+1
        self.following=+1


students_1= students(34567,"pandit")
students_2=students(1234,"aditya")

students_1.follow(students_2)
students_2.follow(students_1)

print(students_1.id)
print(students_1.name)
print(students_2.id)
print(students_2.name)

print(students_1.following)
print(students_1.followers)
print(students_2.following)
print(students_2.followers)