# -*- coding: utf-8 -*-

def choose_iter(elements, length):
	# All the possible combination
	# list(choose_iter([0, 1, 2],2)) => [(0, 1), (0, 2), (1, 2)]
    for i in xrange(len(elements)):
        if length == 1:
            yield (elements[i],)
        else:
            for next in choose_iter(elements[i+1:len(elements)], length-1):
                yield (elements[i],) + next

def getCombi(L):
	combi = [(0,)]
	if L > 2:
		liste = range(1, L)
		for k in range(1, L):
			combi.extend(choose_iter(liste, k))
	elif L == 2:
		combi = [(0,),(1,)]
	return combi