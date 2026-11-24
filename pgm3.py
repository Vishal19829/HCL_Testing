def isBalanced(s):
    stack = []

    for ch in s:
        if ch == '(' or ch == '{' or ch == '[':
            stack.append(ch)

        else:
            if not stack:
                return False

            top = stack.pop()

            if ch == ')' and top != '(':
                return False
            elif ch == '}' and top != '{':
                return False
            elif ch == ']' and top != '[':
                return False

    return len(stack) == 0


s = input("Enter brackets: ")

if isBalanced(s):
    print("Balanced")
else:
    print("Not Balanced")