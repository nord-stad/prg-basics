import queue
from validators import read_int

number = read_int('Enter natural number: ')

stack = queue.LifoQueue()
n = number

print('Division\tRemainder')
while n > 0:
    remainder = n % 2
    print(f'{n} / 2 = {n // 2}\t{remainder}')
    stack.put(remainder)
    n = n // 2

binary = ''
while not stack.empty():
    binary += str(stack.get())

if binary == '':
    binary = '0'

print('Natural number:', number)
print('Binary number:', binary)