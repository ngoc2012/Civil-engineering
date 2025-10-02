"""
Zone	H
A1	105
A2	115
B1	65
B2	70
B3	55

readCsvList(filename, startLine=2, key=1, delimiter=",")
[{'Zone': 'A1', 'H': 105}, {'Zone': 'A2', 'H': 115}, {'Zone': 'B1', 'H': 65}, ...]

readCsvJsonKeyValue(filename, startLine=2, key=1, value=2, delimiter=",")
{'A1': 105, 'A2': 115, 'B1': 60, 'B2': 50, ...}
"""
def readCsvListList(filename, startLine=2, delimiter=","):
    import re
    integer = re.compile(r"-?\d+")
    fl = re.compile(r"-?\d+(\.\d*)?((e|E)(\+|-)\d+)?")
    output = []
    with open(filename, encoding='utf-8') as f:
        lineNumber = 0
        for line in f:
            # print(line)
            lineNumber += 1
            line = line[:(len(line)-1)]
            if lineNumber >= startLine:
                lineOutput = line.split(delimiter)
                for i,e in enumerate(lineOutput):
                    
                    if integer.fullmatch(e):
                        if not ((e[0] == "0") & (len(e) > 1)):
                            lineOutput[i] = int(e)
                        # else:
                        #     print(e)
                    elif fl.fullmatch(e):
                        lineOutput[i] = float(e)
                    elif len(e) > 0:
                        if (e[0]=="“") & (e[-1]=="”"):
                            # print(e)
                            lineOutput[i] = e[1:][:-1]
                # lineOutput
                output.append(lineOutput)
    return output
    
def readCsvList(filename, startLine=2, keyLine=1, delimiter=","):
    import re
    integer = re.compile(r"-?\d+")
    fl = re.compile(r"-?\d+(\.\d*)?((e|E)(\+|-)\d+)?")
    output = []
    with open(filename, encoding='utf-8') as f:
        lineNumber = 0
        for line in f:
            # print(line)
            lineNumber += 1
            line = line[:(len(line)-1)]
            if lineNumber == keyLine:
                keys = line.split(delimiter)
            if lineNumber >= startLine:
                lineOutput = line.split(delimiter)
                for i,e in enumerate(lineOutput):
                    
                    if integer.fullmatch(e):
                        if not ((e[0] == "0") & (len(e) > 1)):
                            lineOutput[i] = int(e)
                        # else:
                        #     print(e)
                    elif fl.fullmatch(e):
                        lineOutput[i] = float(e)
                    elif len(e) > 0:
                        if (e[0]=="“") & (e[-1]=="”"):
                            # print(e)
                            lineOutput[i] = e[1:][:-1]
                # lineOutput
                output.append({k:lineOutput[i] for i,k in enumerate(keys)})
    return output

def readCsvJsonKeyList(filename, startLine=2, keyLine=1, keyList=[1, 2], delimiter=","):
    import re
    integer = re.compile(r"-?\d+")
    # fl = re.compile(r"-?\d+(\.\d*)?")
    fl = re.compile(r"-?\d+(\.\d*)?((e|E)(\+|-)\d+)?")
    output = {}
    with open(filename) as f:
        lineNumber = 0
        for line in f:
            lineNumber += 1
            line = line[:(len(line)-1)]
            if lineNumber == keyLine:
                keys = line.split(delimiter)
            if lineNumber >= startLine:
                lineOutput = line.split(delimiter)
                for i,e in enumerate(lineOutput):
                    if integer.fullmatch(e):
                        lineOutput[i] = int(e)
                    elif fl.fullmatch(e):
                        lineOutput[i] = float(e)

                if lineOutput[keyList[0]-1] not in output.keys():
                    output[lineOutput[keyList[0]-1]] = {}    
                output[lineOutput[keyList[0]-1]][lineOutput[keyList[1]-1]] = {k:lineOutput[i] for i,k in enumerate(keys)}
    return output

def readCsvJson(filename, startLine=2, keyLine=1, colkey=2, delimiter=",", text=False):
    import re
    integer = re.compile(r"-?\d+")
    # fl = re.compile(r"-?\d+(\.\d*)?")
    fl = re.compile(r"-?\d+(\.\d*)?((e|E)(\+|-)\d+)?")
    output = {}
    with open(filename, encoding='utf-8') as f:
        lineNumber = 0
        for line in f:
            # print(line)
            lineNumber += 1
            line = line[:(len(line)-1)]
            if lineNumber == keyLine:
                keys = line.split(delimiter)
            if lineNumber >= startLine:
                lineOutput = line.split(delimiter)
                if not text:
                    for i,e in enumerate(lineOutput):
                        if integer.fullmatch(e):
                            lineOutput[i] = int(e)
                        elif fl.fullmatch(e):
                            lineOutput[i] = float(e)

                # output[lineOutput[colkey-1]] = {k:lineOutput[i] for i,k in enumerate(keys) if (i != (colkey-1))}
                output[lineOutput[colkey-1]] = {k:lineOutput[i] for i,k in enumerate(keys)}
    return output

def readCsvJsonStr(txt, startLine=2, keyLine=1, colkey=2, delimiter=",", text=False):
    import re
    integer = re.compile(r"-?\d+")
    # fl = re.compile(r"-?\d+(\.\d*)?")
    fl = re.compile(r"-?\d+(\.\d*)?((e|E)(\+|-)\d+)?")
    output = {}
    lineNumber = 0
    for line in txt.split('\n')[:-1]:
        lineNumber += 1
        if lineNumber == keyLine:
            keys = line.split(delimiter)
        if lineNumber >= startLine:
            lineOutput = line.split(delimiter)
            if not text:
                for i,e in enumerate(lineOutput):
                    if integer.fullmatch(e):
                        lineOutput[i] = int(e)
                    elif fl.fullmatch(e):
                        lineOutput[i] = float(e)

            # output[lineOutput[colkey-1]] = {k:lineOutput[i] for i,k in enumerate(keys) if (i != (colkey-1))}
            output[lineOutput[colkey-1]] = {k:lineOutput[i] for i,k in enumerate(keys)}
    return output

def readCsvJsonKeyValue(filename, startLine=2, key=1, value=2, delimiter=","):
    import re
    integer = re.compile(r"-?\d+")
    # fl = re.compile(r"-?\d+(\.\d*)?")
    fl = re.compile(r"-?\d+(\.\d*)?((e|E)(\+|-)\d+)?")
    output = {}
    with open(filename) as f:
        lineNumber = 0
        for line in f:
            lineNumber += 1
            if lineNumber >= startLine:
                lineOutput = line[:(len(line)-1)].split(delimiter)
                for i,e in enumerate(lineOutput):
                    if integer.fullmatch(e):
                        lineOutput[i] = int(e)
                    elif fl.fullmatch(e):
                        lineOutput[i] = float(e)

                output[lineOutput[key-1]] = lineOutput[value-1]
    return output

def readCsv(filename):
    # global user, project, filename, fullname
    # user = uri_to_iri(request.GET.get('user'))
    # project = uri_to_iri(request.GET.get('project'))
    # filename = uri_to_iri(request.GET.get('filename'))

    # checkError()

    import csv
    rows = []
    cols = []

    with open(filename, newline='') as csvfile:
        spamreader = csv.reader(csvfile, delimiter=',', quotechar='|')
        i = 0
        for row in spamreader:
            row0 = []
            if i == 0:
                for ic, c in enumerate(row):
                    cols.append(c)
            else:
                for ic, c in enumerate(row):
                    row0.append(c)
                rows.append(row0)
            i += 1

    # with open(filename, newline='') as csvfile:
    #     spamreader = csv.reader(csvfile, delimiter=',', quotechar='|')
    #     i = 0
    #     for row in spamreader:
    #         row0 = dict()
    #         if i == 0:
    #             for ic, c in enumerate(row):
    #                 cols.append({
    #                     "Header": c,
    #                     "accessor": "col" + str(ic+1)
    #                 })
    #         else:
    #             for ic, c in enumerate(row):
    #                 row0["col" + str(ic+1)] = c
    #             rows.append(row0)
    #         i += 1

    # [
    #     {
    #       col1: 'Hello',
    #       col2: 'World',
    #     },
    #     {
    #       col1: 'react-table',
    #       col2: 'rocks',
    #     },
    #     {
    #       col1: 'whatever',
    #       col2: 'you want',
    #     },
    #   ]
    
    # [
    #     {
    #       Header: 'Column 1',
    #       accessor: 'col1', // accessor is the "key" in the data
    #     },
    #     {
    #       Header: 'Column 2',
    #       accessor: 'col2',
    #     },
    #   ]

    return {"rows": rows, "cols": cols}
