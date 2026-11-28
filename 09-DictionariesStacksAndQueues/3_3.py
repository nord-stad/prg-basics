import queue

expression1 = "[(2+3)*4+5]/6-{(7*8)+[4]}"
expression2 = "[(2+3]/4)"
expression3 = "(2-3*4+(5/6)"

PAIRS = {')': '(', ']': '[', '}': '{'}

def brackets_ok(expression):
    stack = queue.LifoQueue()
    for char in expression:
        if char in '([{':
            stack.put(char)
        elif char in ')]}':
            if stack.empty():
                return False
            if stack.get() != PAIRS[char]:
                return False
    return stack.empty()


for expression in [expression1, expression2, expression3]:
    if brackets_ok(expression):
        print(expression, '-> brackets are correct')
    else:
        print(expression, '-> brackets are NOT correct')
