import random

class Thermometer:
    MIN_TEMP = 34.0
    MAX_TEMP = 42.0

    def __init__(self):
        self.is_on = False
        self.temperature = None     # no measurement yet

    def turn_on(self):
        self.is_on = True
        print('Thermometer is on.')

    def turn_off(self):
        self.is_on = False
        self.temperature = None
        print('Thermometer is off.')

    def measure(self):
        if not self.is_on:
            print('Turn the thermometer on first.')
            return
        # random value 34.0-42.0 with an accuracy of 0.1 degree
        self.temperature = random.randint(340, 420) / 10

    def display(self):
        if not self.is_on:
            print('Thermometer is off.')
        elif self.temperature is None:
            print('No measurement yet.')
        else:
            message = f'Temperature: {self.temperature:.1f}C'
            if self.temperature >= 37.0:
                message += ' (fever)'
            if self.temperature >= 41.0:
                message += ' CRITICAL TEMPERATURE!!'
            print(message)
