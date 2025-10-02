
# ============================== ALGO =============================

"""
floor: 3//2 = 1
ceil: -(-3//2) = 2
modulo: 6%2 = 0, 7%2 = 1
n.sort()
list of integer to string: ' '.join([str(i) for i in n])
string to list of characters: list(s)
Look in dict 10000x faster than list
Reverse range: range(start, stop, step) => range(3, -1, -1) = [3, 2, 1, 0]

some_list[-1] : last élément
>>> some_list = [1, 2, 3]
>>> some_list[-1] = 5 # Set the last element
>>> some_list[-2] = 3 # Set the second to last element
>>> some_list
[1, 3, 5]

a = [1,2,3] => b = a.pop() => b = 3, a = [1,2]

===================================================================
collections.namedtuple
namedtuple()

factory function for creating tuple subclasses with named fields


===================================================================
Default class methods:

class Point3D(object):
    def __init__(self,a,b,c):
        self.x = a
        self.y = b
        self.z = c
    def __repr__(self):
        return "Point3D(%d, %d, %d)" % (self.x, self.y, self.z)
    def __str__(self):
        return "(%d, %d, %d)" % (self.x, self.y, self.z)
    

A hash is an fixed sized integer that identifies a particular value. 
Each value needs to have its own hash, so for the same value you will get the same hash even if it's not the same object.

hash("Look at me!") => 4343814758193556824

my_point = Point3D(1, 2, 3)
print `my_point` # __repr__ gets called automatically
print my_point # __str__ gets called automatically
Output ...

Point3D(1, 2, 3)
(1, 2, 3)

===================================================================
defaultdict:
A defaultdict works exactly like a normal dict, but it is initialized with a function (“default factory”) that takes no arguments and provides the default value for a nonexistent key.
whenever you need a dictionary, and each element’s value should start with a default value, use a defaultdict.

from collections import defaultdict
food_list = 'spam spam spam spam spam spam eggs spam'.split()
food_count = defaultdict(int) # default value of int is 0
for food in food_list:
    food_count[food] += 1 # increment element's value by 1

=>
defaultdict(<type 'int'>, {'eggs': 1, 'spam': 7})

from collections import defaultdict
city_list = [('TX','Austin'), ('TX','Houston'), ('NY','Albany'), ('NY', 'Syracuse'), ('NY', 'Buffalo'), ('NY', 'Rochester'), ('TX', 'Dallas'), ('CA','Sacramento'), ('CA', 'Palo Alto'), ('GA', 'Atlanta')]

cities_by_state = defaultdict(list)
for state, city in city_list:
    cities_by_state[state].append(city)

for state, cities in cities_by_state.iteritems():
    print state, ', '.join(cities)

NY Albany, Syracuse, Buffalo, Rochester
CA Sacramento, Palo Alto
GA Atlanta
TX Austin, Houston, Dallas

====================================================
Sets are another standard Python data type that also store values. The major difference is that sets, unlike lists or tuples, cannot have multiple occurrences of the same element and store "unordered" values.
Because sets cannot have multiple occurrences of the same element, it makes sets highly useful to efficiently remove duplicate values from a list or tuple and to perform common math operations like "unions" and "intersections" (very fast).

set methode:
set({1: 'for', 3: 'geeks', 4: 'geeks'}) = {1, 3, 4}

Methods for set:
Union: (all the unique values in two sets) {Union s|t : O(len(s)+len(t))}
    set1.union(set2)
    set1 | set2
Intersection: (set of all values that are values of both set1 and set2)
    set1.intersection(set2)
    set1 & set2
Disjoint: (make sure that two sets have no value in common)
    set1.isdisjoint(set2) => True or False
Difference: (set of all values of set1 that are not values of set2) {Difference s-t : O(len(s))}
    set1.difference(set2)
    set1 - set2
Symmetric difference: (set of all values that are values of exactly one of two sets, but not both)
    set1.symmetric_difference(set2)
    set1 ^ set2

https://wiki.python.org/moin/TimeComplexity
Membership Tests (highly optimized, equivalent dict): (a lot more efficiently than lists)
value in set1 => True or False

Subset: (If every value of the set1 is also a value of the set2)
    set1.issubset(set2)

Frozensets: (nested set: The problem with nested sets is that you cannot normally have nested sets as sets cannot contain mutable values including sets)
immutableSet = frozenset()
nestedSets = set([frozenset()])

======================================================
List to function arguments: foo(*values)
Dict to function arguments:
d = {'a': 1, 'b': 2}
def foo(a, b):
    pass
foo(**d)

=====================================================
immutable: unchanging over time or unable to be changed.

=====================================================
tuple vs list
Use a tuple when you know what information goes in the container that it is. For example, when you want to store a person’s credentials for your website.
person=('ABC','admin','12345')
we can only set immutable values like tuples as keys for dict

But when you want to store similar elements, like in an array in C++, you should use a list.
groceries=['bread','butter','cheese']

=====================================================
dict([('A', 1), ('B', 2), ('C', 3)]) = {'B': [2], 'A': [1], 'C': [3]}

=====================================================
collections - High-performance container datatypes
This module implements specialized container datatypes providing alternatives to Python’s general purpose built-in containers, dict, list, set, and tuple.

namedtuple() : factory function for creating tuple subclasses with named fields

deque :  list-like container with fast appends and pops on either end

Counter : dict subclass for counting hashable objects

OrderedDict : dict subclass that remembers the order entries were added

defaultdict : dict subclass that calls a factory function to supply missing values

=====================================================
Python List Methods
append() - Add an element to the end of the list
extend() - Add all elements of a list to the another list
insert() - Insert an item at the defined index
remove() - Removes an item from the list
pop() - Removes and returns an element at the given index {O(1)}
    The pop() method removes and "returns the last item" if index is not provided. This helps us implement lists as stacks (first in, last out data structure).
clear() - Removes all items from the list
index() - Returns the index of the first matched item
count() - Returns the count of number of items passed as an argument
sort() - Sort items in a list in ascending order
reverse() - Reverse the order of items in the list
copy() - Returns a shallow copy of the list

+ : combine two lists (concatenation)
    odd = [1, 3, 5] + [9, 7, 5] = [1, 3, 5, 9, 7, 5]
* : repeats a list for the given number of times.
    ["re"] * 3 = ["re", "re", "re"]

=====================================================
line_profiler
Line #: The line number in the file.
Hits: The number of times that line was executed.
Time: The total amount of time spent executing the line in the timer's units. In the header information before the tables, you will see a line "Timer unit:" giving the conversion factor to seconds. It may be different on different systems.
Per Hit: The average amount of time spent executing the line once in the timer's units.
% Time: The percentage of time spent on that line relative to the total amount of recorded time spent in the function.
Line Contents: The actual source code. Note that this is always read from disk when the formatted results are viewed, not when the code was executed. If you have edited the file in the meantime, the lines will not match up, and the formatter may not even be able to locate the function for display.

=====================================================
stack:
A stack (sometimes called a “push-down stack”) is an ordered collection of items where the addition of new items and the removal of existing items always takes place at the same end. (LIFO, last-in first-out)
Exemple: Stack of books

queue:
A queue is an ordered collection of items where the addition of new items happens at one end, called the “rear,” and the removal of existing items occurs at the other end, commonly called the “front.”(FIFO, first-in first-out)
Exemple: Printing queue

Recursive:
Like the robots of Asimov, all recursive algorithms must obey three important laws:
A recursive algorithm must have a base case.
A recursive algorithm must change its state and move toward the base case.
A recursive algorithm must call itself, recursively.



"""