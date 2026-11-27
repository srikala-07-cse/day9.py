class vehicle:
    def start(self):
        print("start vehicle")
class car(vehicle):
    def horn(self):
        print("beep beep")
c=car()
c.start()
c.horn()
