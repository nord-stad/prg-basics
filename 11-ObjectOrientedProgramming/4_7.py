class Statistics:
    def __init__(self):
        self.numbers = []

    def add_number(self):
        while True:
            try:
                number = float(input('Enter a number: ').replace(',', '.'))
                break
            except ValueError:
                print('This is not a number, try again.')
        if number == int(number):
            number = int(number)
        self.numbers.append(number)

    def display_numbers(self):
        print('Numbers:', ' '.join(str(n) for n in self.numbers))

    def maximum(self):
        largest = self.numbers[0]
        for n in self.numbers:
            if n > largest:
                largest = n
        return largest

    def minimum(self):
        smallest = self.numbers[0]
        for n in self.numbers:
            if n < smallest:
                smallest = n
        return smallest

    def mean(self):
        total = 0
        for n in self.numbers:
            total += n
        return total / len(self.numbers)

    def median(self):
        ordered = sorted(self.numbers)
        middle = len(ordered) // 2
        if len(ordered) % 2 == 1:
            return ordered[middle]
        return (ordered[middle - 1] + ordered[middle]) / 2

    def print_statistics(self):
        if len(self.numbers) == 0:
            print('No numbers.')
            return
        print(f'Minimum: {self.minimum()}')
        print(f'Maximum: {self.maximum()}')
        print(f'Mean:    {round(self.mean(), 2)}')
        print(f'Median:  {self.median()}')


def main():
    stats = Statistics()
    count = 5
    for i in range(count):
        stats.add_number()
    print()
    stats.display_numbers()
    stats.print_statistics()


if __name__ == "__main__":
    main()
