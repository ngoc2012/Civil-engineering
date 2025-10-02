# -*- coding: utf-8 -*-

from uniformTxtLen import uniformTxtLen

def displayTable(table, firstColWidth, colWidth):
    for row in table:
        for i, col in enumerate(row):
            width = colWidth
            if i == 0:
                width = firstColWidth
            print(uniformTxtLen(col, width)).decode('utf-8')