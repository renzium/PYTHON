"""Programming Paradigms:"""
# Declartive
# Procedural
# Object-Oriented : Modularity:  Esier to understand, Resuable, Abstraction, moved between projects
# Function 
# Logic
# Event-Driven
# Flow-Driven

"""Object-Oriented Programming (OOP)
    - Inheritance
    - Encapsulation
    - Polymorphism
    - Abstraction"""



class Alpha:
    """ 
    Public: no underscore prefix
    Protected: single underscore prefix
    Private: double underscore prefix"""
    def __init__(self):
        self._a = 2.  # Protected member ‘a’
        self.__b = 2.  # Private member ‘b’



"""
* Polymorphism: Polymorphism allows objects to be treated as instances of their parent class, enabling a single interface to represent different underlying forms (data types).
* Inheritance: Inheritance is a mechanism where a new class derives properties and behavior from an existing class, promoting code reusability and establishing a hierarchical relationship.
* Abstraction: Abstraction is the concept of hiding complex implementation details and showing only the essential features of an object, often implemented through abstract classes and methods.Method Resolution Order (MRO)
* Encapsulation: Encapsulation is the bundling of data and methods that operate on that data within a class, restricting access to some of the object's components, which helps in information hiding.
e.g 
from abc import ABC,   
class ClassName(ABC):
    pass
"""
def greet():
    print("Hello, World!")
# greet()
print(greet())