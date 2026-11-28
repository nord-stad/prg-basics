# tv_show.py file
# main program
from tv import TV


def main():
    tv = TV()
    tv.turn_on()
    tv.set_channels(['TVP1', 'TVP2', 'Polsat', 'TVN', 'Filmbox',
                     'Discovery', 'National Geographic'])
    tv.set_channel(4)
    tv.show_status()                    # volume 0

    tv.volume_down()                    # cannot go below 0
    tv.show_status()

    for i in range(3):
        tv.volume_up()
    tv.show_status()                    # volume 3

    for i in range(12):                 # try to go beyond 10
        tv.volume_up()
    tv.show_status()                    # volume 10

    tv.volume_down()
    tv.volume_down()
    tv.show_status()                    # volume 8

    tv.turn_off()
    tv.show_status()


if __name__ == "__main__":
    main()
