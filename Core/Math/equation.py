# -*- coding: utf8 -*-

def equation2(a, b, c):
    delta = b*b-4*a*c
    if delta < 0:
        return False
    else:
        return [(-b-pow(delta, 0.5))/2/a, (-b+pow(delta, 0.5))/2/a]