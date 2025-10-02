def binarySearch(alist, item):
    # Ex: [0, 1, 2, 8, 13, 17, 19, 32, 42,51]
    # last = 9
    first = 0
    last = len(alist)-1
    found = False

    while first<=last and not found:
        # mid = 9//2 = 4
        midpoint = (first + last)//2
        if alist[midpoint] == item:
            found = True
        else:
            # 1rd: first=0 last = 3
            if item < alist[midpoint]:
                last = midpoint-1
            # 1rd: first=5 last = 9
            else:
                first = midpoint+1

    return found

testlist = [0, 1, 2, 8, 13, 17, 19, 32, 42,]
print(binarySearch(testlist, 3))
print(binarySearch(testlist, 13))
