# -*- coding: utf-8 -*-

# All functions to look up a table

def rowInter(value, rowVal, rowOut):
    # rowVal = [12.0,	14.0,	16.0,	20.0,	25.0,	32.0,	40.0]
    # rowOut = [34.0,	34.0,	34.0,	34.0,	34.0,	39.0,	46.0]
    if value in rowVal:
        return rowOut[rowVal.index(value)]
    else:
        i = 0
        while (rowVal[i] < value) & (i < (len(rowVal)-1)):
            # print(i, rowVal[i], value)
            i += 1
        if rowVal[len(rowVal)-1] < value:
            i1 = len(rowVal)-2
            i2 = len(rowVal)-1
        elif value < rowVal[0]:
            i1 = 0
            i2 = 1
        else:
            i1 = i-1
            i2 = i
        # print(i1, i2)
        return (rowOut[i1] + (rowOut[i2] - rowOut[i1])*(value - rowVal[i1])/(rowVal[i2] - rowVal[i1]))


# from Core.table import rowInter
# rowVal = [12.0,     14.0,   16.0,   20.0,   25.0,   32.0,   40.0]
# rowOut = [34.0,     34.0,   34.0,   34.0,   34.0,   39.0,   46.0]
# rowInter(13.0, rowVal, rowOut)