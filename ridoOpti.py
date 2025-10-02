# -*- coding: utf-8 -*-
from Parser.CSV.readSolCSVRido import updateRIDO
import sys
from threading import Thread
#import time

def updateModel():
    ridoFileName = sys.argv[1] + '/' + sys.argv[2]+ '.RIO'
    LSTfileName = sys.argv[1] + '/' + sys.argv[2]+ '.LST'
    print("1====", ridoFileName)
    thread = Thread(target=updateRIDO(ridoFileName))
    from RIDOLSTdonnees import RIDOLSTdonnees
    paramLST = RIDOLSTdonnees(LSTfileName)
    from RIDOLSTtables import RIDOLSTtables
    phases = RIDOLSTtables(LSTfileName, paramLST)
    from Core.Dict.getList import txt2List
    listPhases = txt2List(sys.argv[5], ';', [i for i in range(len(phases))])
    print(listPhases)
    print(len(phases))
    param = 0.0
    for i in listPhases:
        param = max(param, phases[i][sys.argv[6]])
    print(param)

    if param > float(sys.argv[7]):
        lines = []
        with open(ridoFileName, encoding='latin-1') as f:
            for line in f:
                if line[0:len(sys.argv[3])+1] == ("#" + sys.argv[3]):
                    print(line)
                    print(float(line[len(sys.argv[3])+2:len(line)]) + float(sys.argv[4]))
                    print(line[0:len(sys.argv[3])+2] + str(float(line[len(sys.argv[3])+2:len(line)]) + float(sys.argv[4])) + '\n')
                    lines.append(line[0:len(sys.argv[3])+2] + str(float(line[len(sys.argv[3])+2:len(line)]) + float(sys.argv[4])) + '\n')
                else:
                    lines.append(line)

        #print(lines)
        fTex = open(ridoFileName, "w", encoding='latin-1')
        fTex.write(''.join(lines))
        fTex.close
        #time.sleep(100.0)
        #updateModel()

if __name__ == "__main__":
    print(sys.argv[1])
    print(sys.argv[2])
    print(sys.argv[3])
    print(sys.argv[4])
    updateModel()
