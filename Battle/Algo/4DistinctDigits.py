def number(x, L):
    liste = []
    i = L-1
    while x > 10:
        minVal = pow(10,i)
        liste.append(x//minVal)
        x = x%minVal
        i -= 1
    
    liste.append(x)
    
    return len(set(liste))

def DistinctDigits(x, L):
    i = pow(10,L-1) # 1000
    maxVal = pow(10,L) # 9999+1
    found = False
    while (i < maxVal) and not found:
        # print(i, number(i, L))
        if number(i, L) <= 4:
            if (i%x == 0):
                found = True
        i += 1

    return i

x = 28951
L = 6
print(DistinctDigits(x, L))
# print(number(3453, 4))
# print(alist)
