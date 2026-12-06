# Create two classes:
# 1. Engine class with a method start() that prints "Engine Started".
# 2. Car class that creates an Engine object inside its constructor.
# 3. Create a method start_car() in Car that calls the Engine's start() method.
# 4. Create one Car object and call start_car().

class Engine:
    def start(self):
        print("Engine Started")

class Car:
    def __init__(self):
        self.engine = Engine()

    def start_car(self):
        self.engine.start()
                
c1 = Car()
c1.start_car()