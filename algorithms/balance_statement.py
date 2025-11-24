# Check if a programming statement is balanced using a stack

def is_balanced(string):
    statement_stack = []

    for c in string:
        if c in ['(', '{', '[']:
            statement_stack.append(c)

        if c in [')', ']', '}']:
            if len(statement_stack) == 0:
                return False
            test = statement_stack.pop()
            if test == ')' and c != '(':
                return False
            if test == '}' and c != '{':
                return False
            if test == ']' and c != '[':
                return False

    if len(statement_stack) > 0:
        return False

    return True


test_statements = [
    "print('Hello World!')",
    "a(x[i]) == b(x[i])",
    "c for c in a(x)}",
    "(",
    "}"
]

for statement in test_statements:
    print(f"{statement} balanced: {is_balanced(statement)}")
