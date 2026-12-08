'''def is_balanced(expression):
    stack = []

    for char in expression:
        if char in "{[(":
            stack.append(char)

        else:
            if not stack:
                return False

            top = stack.pop()

        if ((char == "}" and top != "{") or
            (char == "]" and top != "[") or
            (char == ")" and top != "(")) :
            return False
    return len(stack) == 0

if is_balanced("{[()]}"):
    print("Balanced paranthasis")
else:
    print("Not Balanced paranthasis")'''







def isbalanced(expression):
    stack = []

    for char in expression:
        if char in "{[(":
            stack.append(char)
        else:
            if not stack:
                return False

            top = stack.pop()

        if ((char == "}" and top != "{") or
            (char == "]" and top != "[") or
            (char == ")" and top != "(")) :
            return False

    return len(stack) == 0

if isbalanced("{[[()]]}"):
    print("Balanaced")
else:
    print("Not Balanced")