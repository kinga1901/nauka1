class Property:
    def __init__(self, area, rooms, price, address):
        self.area = area
        self.rooms = rooms
        self.price = price
        self.address = address
class House(Property):
    def __init__(self, area, rooms, price, address, plot):
        self.area = area
        self.rooms = rooms
        self.price = price
        self.address = address
        self.plot = plot
    def __str__(self):
        return f"Dom: {self.area} m2, {self.rooms} pokoi, {self.price} zł, {self.address}, działka: {self.plot}m2"

class Flat(Property):
    def __init__(self, area, rooms, price, address, floor):
        self.area = area
        self.rooms = rooms
        self.price = price
        self.address = address
        self.floor = floor
    def __str__(self):
        return f"Mieszkanie: {self.area} m2, {self.rooms} pokoi, {self.price} zł, {self.address}, działka: {self.floor}m2"
house1=House(110,3,750000,"Różana 2",40)
flat1=Flat(50,2,300000,"Młyńska 30",1)
print(house1)
print(flat1)

