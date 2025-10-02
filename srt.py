# -*- coding: utf-8 -*-

import re
from datetime import timedelta


regex = re.compile(r'(?P<hours>\d\d):(?P<minutes>\d\d):(?P<seconds>\d\d),(?P<milliseconds>\d\d\d)')

def parse_time(time_str):
    parts = regex.match(time_str)
    if not parts:
        return
    parts = parts.groupdict()
    time_params = {}
    for (name, param) in parts.items():
        if param:
            time_params[name] = int(param)
    return timedelta(**time_params)

# "00:04:04,035", "00:01:00,000" 
# def changeTimer(strtime, changetime, plus=True):
#     from datetime import datetime, timedelta
#     utc_time = datetime.strptime(strtime, '%H:%M:%S,%f')
#     epoch = datetime(1900, 1, 1)
#     td = utc_time - epoch
#     if plus == "plus":
#         td = td + datetime.strptime(changetime, '%H:%M:%S,%f')
#     else:
#         td = td - datetime.strptime(changetime, '%H:%M:%S,%f')
#     td = td - epoch
#     txt = str(td)
#     # Add "0" before time less than 1hour
#     if td.seconds < 3600:
#         txt = '0' + txt
#     txt = txt.replace('.', ',')
#     txt = txt[:12]
#     return txt

def changeTimer(strtime, changetime, plus=True):
    if plus:
        td = parse_time(strtime) + parse_time(changetime)
    else:
        td = parse_time(strtime) - parse_time(changetime)
    txt = str(td)
    # Add "0" before time less than 1hour
    # print(td, td.seconds)
    if td.seconds < 36000:
        txt = '0' + txt
    if td.microseconds == 0:
        txt += ',000'
    txt = txt.replace('.', ',')
    txt = txt[:12]
    return txt

# print(changeTimer("00:04:04,035", "00:01:00,000", plus=False))
# import re

# filename = "C:/Users/mnnguyen/Videos/Films/The Cider House Rules (1999).srt"
# changetime = "00:00:00,100"
# plus = True
# #12345678901234567890123456789
# #00:03:54,860 --> 00:03:57,329
# txtAll = ""
# with open(filename) as f:
#     for line in f:
#         if re.match(r"\d\d:\d\d:\d\d,\d\d\d --> \d\d:\d\d:\d\d,\d\d\d", line):
#             txt1 = line[:12]
#             txt2 = line[17:]
#             txt2 = txt2[:12]
#             # print(changeTimer(txt1, changetime, plus) + " --> " + changeTimer(txt2, changetime, plus) + '\n')
#             txtAll += changeTimer(txt1, changetime, plus) + " --> " + changeTimer(txt2, changetime, plus) + '\n'
#         else:
#             txtAll += line

# with open(filename,'w') as f:
#     f.write(txtAll)

import re
txtAll = ""
filename = "C:/Users/mnnguyen/Desktop/Ultimate Spider Man - 1x01 - Great Power.PDTV.RAWNiTRO.fr.srt"
txtList = []
with open(filename) as f:
    for line in f:
        if re.match(r"\d\d:\d\d:\d\d,\d\d\d --> \d\d:\d\d:\d\d,\d\d\d", line):
            txtAll = ""
            txt1 = line[:12]
            txt2 = line[17:]
            txt2 = txt2[:12]
            # print(changeTimer(txt1, changetime, plus) + " --> " + changeTimer(txt2, changetime, plus) + '\n')
            # txtAll += changeTimer(txt1, changetime, plus) + " --> " + changeTimer(txt2, changetime, plus) + '\n'
        else:
            txtAll += line
        if line=='\n':
            old = ['\n', '<i>', '</i>']
            new = [' ',  '',    '']
            for o, n in zip(old, new):
                txtAll = txtAll.replace(o, n)
            print(txtAll)
            txtList.append(txtAll)

import pyttsx3 
engine = pyttsx3.init()
engine.say(txtList[-3]) 

engine.runAndWait() 
# engine.say("Je sais que tu es là quelque part,menace rampante.") 
# import pyttsx3 
# import time
# # initialise the pyttsx3 engine 
# engine = pyttsx3.init() 
# # convert text to speech 
# start = time.time()
# engine.say("Je sais que tu es là quelque part,menace rampante.") 
# engine.runAndWait() 
# engine.say("des ces scélérats masqués,alors écoutez !")
# engine.runAndWait() 
# end = time.time()

