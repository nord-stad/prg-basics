from tv import TV

def main():
    tv = TV()
    tv.turn_on()
    tv.set_channels(['TVP1', 'TVP2', 'Polsat', 'TVN', 'Filmbox', 'Discovery', 'National Geographic'])
    tv.set_channel(1)
    tv.show_status()
    tv.volume_down()
    tv.show_status()
    for i in range(12):
        tv.volume_up()
        tv.show_status()
    for i in range(12):
        tv.volume_down()
        tv.show_status()
    tv.turn_off()
    tv.show_status()


if __name__ == "__main__":
    main()
