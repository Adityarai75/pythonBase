class Animal:
    def speak(self):
        print("ame generic animal sound")
    
class dog(Animal):
    def speak(self):
        
        print("woof woof!")
    
generic_animal = Animal()
my_dog = dog()
my_dog.speak()