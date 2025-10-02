# -*- coding: utf-8 -*-

def merge_two_dicts(x, y):
    z = x.copy()   # start with x's keys and values
    for key in z.keys():
        if key in y.keys():
            z[key].update(y[key])
    for key in y.keys():
        if key not in z.keys():
            z[key] = y[key]
    return z