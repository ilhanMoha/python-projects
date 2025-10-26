class Dog:
    def __init__(self, name, bread):
        self.name = name
        self.bread = bread

    def bark(self):
        print(self.bread)

    def dogname(self):
        print(self.name)

my_dog = Dog(name ="Tom", bread = 'woof')
my_dog.bark()
my_dog.dogname()
