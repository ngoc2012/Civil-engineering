"""
Recursion - Dynamic Programming
Problem: Making change using the fewest coins

Suppose a customer puts in a dollar bill and purchases an item for 37 cents. 
What is the smallest number of coins you can use to make change? 
The answer is six coins: two quarters (2 x 25 cent), one dime (10 cent), and three pennies.

Solutions:
1. Greedy method:
We start with the largest coin in our arsenal (a quarter) and use as many of those as possible, then we go to the next lowest coin value and use as many of those as possible. 
This first approach is called a greedy method because we try to solve as big a piece of the problem as possible right away.
Work fine with 1, 5, 10, and 25 cent coins.
With the addition of the 21 cent coin the greedy method would still find the solution to be six coins. However, the optimal answer is three 21 cent pieces.

2. Base solution (Recursion):
Find the minimum of a penny plus the number of coins needed to make change for the original amount minus a penny,
Find the minimum of a penny plus the number of coins needed to make change for the original amount minus 5 cents,
Find the minimum of a penny plus the number of coins needed to make change for the original amount minus 10 cents, 
Find the minimum of a penny plus the number of coins needed to make change for the original amount minus 25 cents,
f(x) = min( 1 + f(1), 1 + f(5), 1 + f(10), 1+ f(25) ) 
or f(x) = min(1+f(x)|x ϵ {1, 5, 10, 25}) (nota: varepsilon)
...
=> it takes 67,716,925 recursive calls to find the optimal solution to the 4 coins, 63 cents problem
Exemple for 26 cents:
==============================================
26 => ((1, 25), (5, 21), (10, 16), (25, 1)),
==============================================
(1, 25) => (1, 25) OK
(5,21) => ((1, 20), (5, 16), (10, 11)) 
(10, 16) => ((1, 15), (10, 6))
(25,1) => (25,1) OK
==============================================
(1,20) => ((1, 19), (5, 15), (10, 10))
(10,16) => ((1, 15), (5, 11), (10, 6))
==============================================
For example, the graph shows that the algorithm would recalculate the optimal number of coins to make change for 15 cents at least three times. 
Each of these computations to find the optimal number of coins for 15 cents itself takes 52 function calls.

"""
# Base solution
# def recMC(coinValueList,change):
#     minCoins = change
#     if change in coinValueList:
#         return 1
#     else:
#         for i in [c for c in coinValueList if c <= change]:
#             numCoins = 1 + recMC(coinValueList,change-i)
#             if numCoins < minCoins:
#                 minCoins = numCoins
#     return minCoins

# print(recMC([1,5,10,25],63))
"""
3. Base solution optimized
The key to cutting down on the amount of work we do is to remember some of the past results so we can avoid recomputing results we already know. A simple solution is to store the results for the minimum number of coins in a table when we find them. Then before we compute a new minimum, we first check the table to see if a result is already known. If there is already a result in the table, we use the value from the table rather than recomputing. ActiveCode 1 shows a modified algorithm to incorporate our table lookup scheme.
Although the algorithm in AcitveCode 1 is correct, it looks and feels like a bit of a hack. Also, if we look at the knownResults lists we can see that there are some holes in the table. In fact the term for what we have done is not dynamic programming but rather we have improved the performance of our program by using a technique known as “memoization,” or more commonly called “caching.”

"""

# Base solution optimized
# def recDC(coinValueList,change,knownResults):
#    minCoins = change
#    if change in coinValueList:
#       knownResults[change] = 1
#       return 1
#    elif knownResults[change] > 0:
#       return knownResults[change]
#    else:
#        for i in [c for c in coinValueList if c <= change]:
#          numCoins = 1 + recDC(coinValueList, change-i,
#                               knownResults)
#          if numCoins < minCoins:
#             minCoins = numCoins
#             knownResults[change] = minCoins
#    return minCoins

# print(recDC([1,5,10,25],63,[0]*64))

"""
4. Dynamic approche
A truly dynamic programming algorithm will take a more systematic approach to the problem. Our dynamic programming solution is going to start with making change for one cent and systematically work its way up to the amount of change we require. This guarantees us that at each step of the algorithm we already know the minimum number of coins needed to make change for any smaller amount.

Let’s look at how we would fill in a table of minimum coins to use in making change for 11 cents.

1st step: for the first 3 types  of coins, we do manually

We start with one cent. The only solution possible is one coin (a penny)
Solution array: [(1, 1)]
The next row shows the minimum for two cents. Again, the only solution is two pennies. 
Solution array: [(1, 1), (2, 2)]
....
Solution array: [(1, 1), (2, 2), (3, 3), (4, 4)]

The fifth row is where things get interesting. Now we have two options to consider, five pennies or one nickel. 
How do we decide which is best? 
We consult the table and see that the number of coins needed to make change for four cents is four, plus one more penny to make five, equals five coins.
Or we can look at zero cents plus one more nickel to make five cents equals 1 coin. Since the minimum of one and five is one we store 1 in the table.
Solution array: [(1, 1), (2, 2), (3, 3), (4, 4), (5, 1)]
...
Solution array: [(1, 1), (2, 2), (3, 3), (4, 4), (5, 1), (6, 2), (7, 3), (8, 4), (9, 5), (10, 1)]

2nd step: We chase back the find the solution for 11:
solution for 11 with coin 1 cent: 11 - 1 = 10 coins ( look back in the table, we find solution with 1 coin)
solution for 11 with coin 5 cents: 11 - 5 = 6 coins ( look back in the table, we find solution with 1 coin)
solution for 11 with coin 10 cents: 11 - 10 = 1 coins ( look back in the table, we find solution with 1 coin)
=> min for 11 cents is 2 coins

"""

def dpMakeChange(coinValueList,change,minCoins):
   # coinValueList = [1, 5, 10, 25]
   for cents in range(change+1):
      # Worst case with all pennies
      minCoins[cents] = cents
      """
      cents = 0 => j ϵ []
      cents = 3 => j ϵ [1]
      cents = 7 => j ϵ [1, 5]
      cents = 11 => j ϵ [1, 5, 10]
      """
      for j in [c for c in coinValueList if c <= cents]:
            """
            cents = 0 => minCoins = [0, 0, 0 ... 0]
            cents = 1 => minCoins = [0, 0, 0 ... 0]
            cents = 3 => minCoins = [0, 1, 2, 0 ... 0]
            cents = 5 => minCoins = [0, 1, 2, 3, 4, 0, 0 ... 0]
               => minCoins[cents-{j=1}] = minCoins[4] = 4
               => minCoins[cents-{j=5}] = minCoins[0] = 0
            cents = 11 => minCoins = [1, 2 ... 5, 1, 0 ... 0]
               => minCoins[cents-{j=1}] = minCoins[1] = 1
               => minCoins[cents-{j=5}] = minCoins[6] = 2
               => minCoins[cents-{j=10}] = minCoins[10] = 1
            """
            minCoins[cents] = min(minCoins[cents], minCoins[cents-j]+1)
            # if minCoins[cents-j] + 1 < coinCount:
            #    coinCount = minCoins[cents-j]+1
      # minCoins[cents] = coinCount
   return minCoins[change]

print(dpMakeChange([1,5,10,25],63,[0]*64))