class Point:
    def __init__(self,x,y):
        self.x = x
        self.y = y

    def set(self,x,y):
        self.x = x
        self.y = y
    def show(self):
        print(f"point({self.x},{self.y})")




car = Point(6,7)
blink = Point(3,4)
car.show()
blink.show()



