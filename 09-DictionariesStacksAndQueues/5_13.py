import queue

stack = queue.LifoQueue()

def clear(stack):
    while not stack.empty():
        stack.get()

def calculate(a, b, operator):
    if operator == '+':
        return a + b
    if operator == '-':
        return a - b
    if operator == '*':
        return a * b
    if operator == '/':
        return a / b


print('RPN CALCULATOR (q = quit)')
running = True
while running:
    line = input('> ')
    for value in line.split():
        value = value.replace('–', '-')

        if value == 'q':
            running = False
            break

        elif value in ['+', '-', '*', '/']:
            if stack.qsize() < 2:
                print('Error: not enough numbers on the stack.')
                clear(stack)
                break
            b = stack.get()
            a = stack.get()
            if value == '/' and b == 0:
                print('Error: division by zero.')
                clear(stack)
                break
            stack.put(calculate(a, b, value))

        elif value == '=':
            if stack.empty():
                print('Error: the stack is empty.')
            else:
                result = stack.get()
                if result == int(result):
                    result = int(result)
                print('Result:', result)
                clear(stack)

        else:
            try:
                stack.put(float(value))
            except ValueError:
                print('Error: unknown value', value)
                clear(stack)
                break