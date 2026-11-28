class Phone():
    def __init__(self, brand, model):
        # states
        self.brand = brand
        self.model = model
        self.is_on = False
        self.battery_level = 100        # in percent
        self.volume = 5                 # 0-10
        self.apps = []

    # behaviours
    def turn_on(self):
        self.is_on = True
        print(f'{self.brand} {self.model} is turning on...')

    def turn_off(self):
        self.is_on = False
        print(f'{self.brand} {self.model} is turning off...')

    def install_app(self, app_name):
        if self.is_on:
            self.apps.append(app_name)
            print(f'App {app_name} installed.')
        else:
            print('Turn the phone on first.')

    def make_call(self, number):
        if not self.is_on:
            print('Turn the phone on first.')
        elif self.battery_level < 5:
            print('Battery too low to make a call.')
        else:
            print(f'Calling {number}...')
            self.battery_level -= 5

    def charge(self):
        self.battery_level = 100
        print('Battery fully charged.')

    def increase_volume(self):
        if self.volume < 10:
            self.volume += 1

    def show_properties(self):
        print(f'Phone:   {self.brand} {self.model}')
        print(f'Status:  {"on" if self.is_on else "off"}')
        print(f'Battery: {self.battery_level}%')
        print(f'Volume:  {self.volume}')
        print(f'Apps:    {", ".join(self.apps) if self.apps else "none"}')


def main():
    phone = Phone('iPhone', '18 Pro Max')
    phone.show_properties()
    print()

    phone.install_app('Spotify')        # phone is off
    phone.turn_on()
    phone.install_app('Spotify')
    phone.install_app('WhatsApp')
    phone.make_call('+48 600 100 200')
    phone.make_call('+48 512 345 678')
    phone.increase_volume()
    phone.increase_volume()
    print()

    phone.show_properties()
    print()

    phone.charge()
    phone.turn_off()
    phone.show_properties()


if __name__ == "__main__":
    main()
