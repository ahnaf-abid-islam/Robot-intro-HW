class student:
     type = "AI"
     name = 'Robo_mega'


     def intro(self):
         print("Hi I am a robot")
    
     def details(self):
         print("My name is", self.name)
         print("I am an", self.type, "robot")

ob = student()
ob.intro()
ob.details()
