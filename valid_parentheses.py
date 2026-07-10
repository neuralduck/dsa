def isValid(s: str) -> bool:
    if len(s)%2 != 0:
        return False
    stack = []
    pairs = {')': '(', ']': '[', '}': '{'}
    for sym in s:
        if sym in pairs:
            if stack:
                if stack.pop() != pairs[sym]:
                    return False
                else:
                    continue
            else:
                return False
        stack.append(sym)
    return stack == []