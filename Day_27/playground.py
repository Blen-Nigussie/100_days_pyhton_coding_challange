def add(*args):
    sum = 0
    for n in args:
        sum += n
    return sum

print(add(1,2,3,4,5,6,7,8,9,10))

def calculate(n, **kwargs):
    print(kwargs)
    # for key, value in kwargs.items():
    #     print(key)
    #     print(value)
    n += kwargs["add"]
    n *= kwargs["multiply"]
    print(n)



calculate(2, add=3 , multiply = 4)

class Car:
    def __init__(self, **kw ):
        self.make = kw.get("make")
        self.model = kw.get("model")
        self.year = kw.get("year")
        self.color = kw.get("color")
        #Even if the method is not provided it return none instead of error
        self.seats = kw.get("seats")

my_car = Car(make="Ford", model="Mustang")
print(my_car.make)
print(my_car.model)