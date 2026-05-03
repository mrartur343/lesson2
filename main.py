class Marker:
    def __init__(self, price, color):
        self.price = price
        self.color = color

    def __str__(self):
        return f"Це маркер який пише {self.color} кольором коштує {self.price}"

    def draw(self):
        a = 100
        print("Пише щось ", self.color, " кольором!")


w = Marker(13.0, "синім")
w2 = Marker(23.0, "червоним")
w.draw()
w2.draw()


print(w)