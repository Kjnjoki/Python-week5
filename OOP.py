# Assignment 1: My Book Class

# This is my Book class
class Book:
    # Constructor - this runs when we make a new book
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
        self.current_page = 1
        
    # Method to read the book
    def read(self):
        print("I am reading " + self.title)
  
   # Method to show book info
    def info(self):
        print("Title: " + self.title)
        print("Author: " + self.author)
        print("Pages: " + str(self.pages))
        print("Current page: " + str(self.current_page))

# Making a child class that inherits from Book
class TextBook(Book):
    def __init__(self, title, author, pages, subject):
        super().__init__(title, author, pages)
        self.subject = subject
        
    # This method is only for textbooks
    def study(self):
        print("I am studying " + self.subject + " from " + self.title)

# Activity 2: Animals that move differently

# Parent class
class Animal:
    def __init__(self, name):
        self.name = name
    
    def move(self):
        print(self.name + " is moving")

# Child classes
class Dog(Animal):
    def move(self):
        print(self.name + " is running")

class Fish(Animal):
    def move(self):
        print(self.name + " is swimming")

class Bird(Animal):
    def move(self):
        print(self.name + " is flying")

class Snake(Animal):
    def move(self):
        print(self.name + " is slithering")

# Testing the code

print("=== Testing Book Classes ===")

# Making book objects
book1 = Book("Harry Potter", "J.K. Rowling", 300)
book2 = TextBook("Math Book", "John Smith", 400, "Mathematics")

# Using the methods
book1.read()
book1.info()

print()

book2.read()
book2.study()
book2.info()

print()
print("=== Testing Animal Polymorphism ===")

# Making animal objects
dog = Dog("Buddy")
fish = Fish("Nemo")
bird = Bird("Tweety")
snake = Snake("Slither")

# All animals have move() method but they do it differently
animals = [dog, fish, bird, snake]

for animal in animals:
    animal.move()

print()
print("This is polymorphism - same method name but different actions!")
