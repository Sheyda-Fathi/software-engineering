def eval_postfix(tokens):
    """evaluate a postfix (RPN) expression given as a list of strings"""
    stack = []
    for token in tokens:
        if token in ("+", "-", "*", "/"):
            right = stack.pop()
            left = stack.pop()
            if token == "+":
                stack.append(left + right)
            elif token == "-":
                stack.append(left - right)
            elif token == "*":
                stack.append(left * right)
            else:
                stack.append(int(left / right))
        else:
            stack.append(int(token))
    return stack[-1]


assert eval_postfix(["2", "1", "+", "3", "*"]) == 9
assert eval_postfix(["4", "13", "5", "/", "+"]) == 6
assert eval_postfix(["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"]) == 22
assert eval_postfix(["3", "-4", "*"]) == -12
assert eval_postfix(["7", "-2", "/"]) == -3
print("ok")