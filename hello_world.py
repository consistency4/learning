# def spencer(happy):
#     return f"Hello {happy}!"

# two = spencer("John")
# print(two)



# def emoji(emote):
#     storing = emote.split(" ")
    
#     emote_lookup = { 
#         ":)": ":-)",
#         ":(": ":-("
#     }

#     output = ""
#     for emotes in storing:
#         output += emote_lookup.get(emotes, emotes) + " "
#     return output

# message = input(">")
# print(emoji(message))

# try: 
#     age = int(input("AGE:"))
#     income= 2000
#     risk = income/age
#     print(age)

# except ZeroDivisionError:
#     print('Age cannot be 0')


# except ValueError:
#     print("invalid value")

#use comments for whys and hows
# print("sky is blue")

#you should use classes to model worldy attributes. Always capitalize the first leter in the class


# number = [1,2,3]
# class Point: 
#     def move(self):
#         print("move")

#     def draw(self):
#         print("draw")

# point1 = Point()
# point1.x= 10
# print(point1.x)
# point1.draw()


# class Point: 
#     def __init__(self, x, y):
#         self.x= x
#         self.y=y
#     def move(self):
#         print("move")

#     def draw(self):
#         print("draw")

# point= Point(10,20)
# point.x=10
# print(point.x)

# class Person:
#     def __init__(self, name):
#         self.name= name

#     def talk(self):
#         print(f"Hi i am {self.name}")

# john= Person("John Smith")
# john.talk()

# bob = Person("Bob Smith")
# bob.talk()


# class Mammal:
#     def bark(self):
#         print("bark")

# class Cat(Mammal):
#     def be_annoying(self):
#         print("annoying")
#     pass

# cat1= Cat()
# cat1.

import converters
from converters import kg_to_lbs #importing a specific function with the module 

kg_to_lbs(100)

converters.kg_to_lbs(70)
print(converters.kg_to_lbs)