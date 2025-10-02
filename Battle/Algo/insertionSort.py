def insertionSort(alist):
   # [54,63,93,17,77,31,44,55,20]
   for index in range(1,len(alist)):

     currentvalue = alist[index]  # 17
     position = index             # 3

     while position>0 and alist[position-1]>currentvalue:
         # 1st: [54,63,93,93,77,31,44,55,20]
         # 2nd: [54,63,63,93,77,31,44,55,20]
         # 3rd: [54,54,63,93,77,31,44,55,20]
         alist[position]=alist[position-1]
         position = position-1
     
     # [17,54,63,93,77,31,44,55,20] 
     alist[position]=currentvalue

alist = [54,26,93,17,77,31,44,55,20]
insertionSort(alist)
print(alist)
