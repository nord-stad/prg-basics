from thermometer import Thermometer

def main():
    thermometer = Thermometer()
    thermometer.turn_on()
    thermometer.measure()
    thermometer.display()
    thermometer.turn_off()


if __name__ == "__main__":
    main()
