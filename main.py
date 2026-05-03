class Human:
    def __init__(self, name):
        self.name = name
        self.iq = 100
        self.energy = 100
        self.money = 1

    def hi(self):
        print("Hi! My name is ", self.name)

    def study(self):
        self.iq+=10
        self.energy-=5

    def work(self):
        self.energy-=5
        self.money+=10


class Car:
    def __init__(self, passengers):
        self.passengers = passengers

    def hi_all_passengers(self):
        for p in self.passengers:
            p.hi()

h1 = Human("Arthur")
h2 = Human("Kate")
h3 = Human("Volodymyr")

c = Car([h1, h2, h3])

c.hi_all_passengers()