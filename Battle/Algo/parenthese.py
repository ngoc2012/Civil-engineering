"""

"""
"""
# from pythonds.basic import Stack

def parChecker(symbolString):
    # s = Stack()
    s = []
    balanced = True
    index = 0
    while index < len(symbolString) and balanced:
        symbol = symbolString[index]
        if symbol == "(":
            # s.push(symbol)
            s.append(symbol)
        else:
            # if s.isEmpty():
            if s == []:
                balanced = False
            else:
                s.pop()

        index = index + 1

    # if balanced and s.isEmpty():
    if balanced and (s == []):
        return True
    else:
        return False

print(parChecker('((()))'))
print(parChecker('(()'))
"""

def parChecker(symbolString):
    # s = Stack()
    s = []
    balanced = True
    index = 0
    while index < len(symbolString) and balanced:
        symbol = symbolString[index]
        if symbol in "([{":
            # s.push(symbol)
            s.append(symbol)
        else:
            # if s.isEmpty():
            if s == []:
                balanced = False
            else:
                top = s.pop()
                if not matches(top,symbol):
                       balanced = False
        index = index + 1
    # if balanced and s.isEmpty():
    if balanced and (s == []):
        return True
    else:
        return False

def matches(open,close):
    openClose = {"(": ")", "[": "]", "{": "}"}
    return openClose[open] == close
 
    # opens = "([{"
    # closers = ")]}"
    # return opens.index(open) == closers.index(close)


print(parChecker('{({([][])}())}'))
print(parChecker('[{()]'))


"""

"""