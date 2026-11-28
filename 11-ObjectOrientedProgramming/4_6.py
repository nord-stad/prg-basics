class BankAccount:
    def __init__(self, number):
        digits = number.replace(' ', '')
        if len(digits) != 26 or not digits.isdigit():
            raise ValueError('The account number must have 26 digits')
        self.number = digits
        self.balance = 0.0

    def deposit(self, amount):
        if amount <= 0:
            print('The amount must be greater than 0.')
            return
        self.balance = round(self.balance + amount, 2)

    def withdraw(self, amount):
        if amount <= 0:
            print('The amount must be greater than 0.')
        elif amount > self.balance:
            print('Insufficient funds on the account')
        else:
            self.balance = round(self.balance - amount, 2)

    def formatted_number(self):
        groups = [self.number[:2]]
        for i in range(2, 26, 4):
            groups.append(self.number[i:i + 4])
        return ' '.join(groups)

    def display(self):
        balance = f'{self.balance:.2f}'.replace('.', ',')
        print(f'Bank Account No: {self.formatted_number()}')
        print(f'Balance: PLN {balance}')


def main():
    account = BankAccount('12 3456 5555 9090 1111 0000 7722')
    account.display()
    print()

    account.deposit(25.30)
    account.display()
    print()

    account.withdraw(31.70)
    account.display()
    print()

    account.withdraw(14)
    account.display()


if __name__ == "__main__":
    main()
