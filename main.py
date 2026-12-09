class Transport:
    def __init__(self,number):
        self.number = number

# перевозка пассажира
    def carry_passenger(self):
        print(f"Транспорт с номером {self.number} перевез пассажира")

#летающий транспорт fly - летать
class FlyingTransport(Transport):
    def fly(self):
        print(f"Транспорт с номером {self.number} полетел")

# катер
class Boat(Transport):
    pass

#самолет
class Airplane(FlyingTransport):
    pass

#вертолет
class Helicopter(FlyingTransport):
    pass

def main():
    boat = Boat("A-505")
    airoplane = Airplane("M-356")
    helicopter = Helicopter("k-155")

    boat.carry_passenger()

    airoplane.fly()


    helicopter.fly()
    helicopter.carry_passenger()


if __name__ == "__main__":
    main()
