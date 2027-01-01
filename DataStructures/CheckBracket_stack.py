def CheckBracket(text):
    stack=[]
    for char in text:
        if char=="(":
            stack.append("x")
        elif char==")":
            if len(stack)==0:
                return False
            stack.pop()
    return len(stack)==0