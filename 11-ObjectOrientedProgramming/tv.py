class TV:
    MIN_VOLUME = 0
    MAX_VOLUME = 10

    def __init__(self):
        self.is_on = False
        self.channel_no = 1
        self.channels = []
        self.volume = 0             # initial volume level

    def turn_on(self):
        self.is_on = True

    def turn_off(self):
        self.is_on = False

    def set_channel(self, new_channel_no):
        if new_channel_no >= 1:
            self.channel_no = new_channel_no
        else:
            print('Incorrect channel number')

    def set_channels(self, channels_list):
        self.channels = list(channels_list)

    def show_channels(self):
        print('Channel list:')
        if len(self.channels) == 0:
            print('No channels available')
        for i in range(len(self.channels)):
            print(f'{i + 1}. {self.channels[i]}')

    def volume_up(self):
        if self.volume < TV.MAX_VOLUME:
            self.volume += 1

    def volume_down(self):
        if self.volume > TV.MIN_VOLUME:
            self.volume -= 1

    def show_status(self):
        if self.is_on:
            status = f'TV is on, channel {self.channel_no}'
            if self.channel_no <= len(self.channels):
                status += f' ({self.channels[self.channel_no - 1]})'
            status += f', volume {self.volume}'
            print(status)
        else:
            print('TV is off')
