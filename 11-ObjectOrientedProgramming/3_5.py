from tv import TV

def main():
    tv = TV()
    tv.turn_on()
    tv.set_channels(['TVP1', 'TVP2', 'Polsat', 'TVN', 'Filmbox', 'Discovery', 'National Geographic', 'Eurosport'])
    tv.show_channels()
    print()

    for channel in [4, 7, 8, 2, 12, 5, 1]:
        tv.set_channel(channel)
        tv.show_status()

    tv.turn_off()
    tv.show_status()


if __name__ == "__main__":
    main()
