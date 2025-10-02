import timeit
import random

"""
For our last performance experiment we will compare the performance of the contains operation between lists and dictionaries. In the process we will confirm that the contains operator for lists is O(n) and the contains operator for dictionaries is O(1). The experiment we will use to compare the two is simple. We’ll make a list with a range of numbers in it. Then we will pick numbers at random and check to see if the numbers are in the list. If our performance tables are correct the bigger the list the longer it should take to determine if any one number is contained in the list.

We will repeat the same experiment for a dictionary that contains numbers as the keys. In this experiment we should see that determining whether or not a number is in the dictionary is not only much faster, but the time it takes to check should remain constant even as the dictionary grows larger.
"""

for i in range(10000,1000001,40000):
    t = timeit.Timer("random.randrange(%d) in x"%i,
                     "from __main__ import random,x")
                     
    x = list(range(i))
    lst_time = t.timeit(number=1000)
    x = [j for j in range(i)]
    lst_time2 = t.timeit(number=1000)
    x = [] 
    for j in range(i):
        x.append(j)
    lst_time3 = t.timeit(number=1000)
    x = {j:None for j in range(i)}
    d_time = t.timeit(number=1000)
    print("%d,%10.3f,%10.3f,%10.3f,%10.3f" % (i, lst_time, lst_time2, lst_time3, d_time))

"""
10000,     0.100,     0.084,     0.081,     0.001
50000,     0.375,     0.404,     0.387,     0.001
90000,     0.638,     0.584,     0.605,     0.001
130000,     0.990,     0.885,     0.904,     0.002
170000,     1.235,     1.261,     1.223,     0.002
210000,     1.514,     1.505,     1.443,     0.001
250000,     2.028,     2.142,     2.168,     0.001
"""