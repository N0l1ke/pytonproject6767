def stroka(text):
    stack = []
    skobki = {")": "(", "[": "]", "{": "{"}

    for char in text:
        if char in skobki.values():
            stack.append(char)
        elif char in skobki.keys():
            if not stack or stack[-1] != skobki[char]:
                return False
            stack.pop()
    return len(stack) == 0
print(stroka("[(()"))
