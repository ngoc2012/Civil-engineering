# from pythonds.basic import Stack
"""
def divideBy2(decNumber):
    # remstack = Stack()
    remstack = []
    while decNumber > 0:
        rem = decNumber % 2
        # remstack.push(rem)
        remstack.append(rem)
        decNumber = decNumber // 2

    binString = ""
    while not (remstack == []):
    # while not remstack.isEmpty():
        binString = binString + str(remstack.pop())

    return binString

print(divideBy2(42))
"""

def baseConverter(decNumber,base):
    # Base 2: "01"
    # Base 8: "012345678"
    # Base 12: "0123456789AB"
    # Base 16: "0123456789ABCDEF"
    digits = "0123456789ABCDEF"

    # remstack = Stack()
    remstack = []
    while decNumber > 0:
        rem = decNumber % base   # modulo: 6%2 = 0, 7%2 = 1
        # remstack.push(rem)
        remstack.append(rem)
        decNumber = decNumber // base   # floor: 3//2 = 1

    newString = ""
    # while not remstack.isEmpty():
    while not (remstack == []):
        newString = newString + digits[remstack.pop()]

    return newString

print(baseConverter(25564,2))
print(baseConverter(25564,12))
print(baseConverter(25564,16))
