# -*- coding: utf-8 -*-

def setLabelPanneaux(panneauList, listJoinPan):
	from Core.Dict.getList import txt2List
	
	# print(listJoinPan['list'])
	for listing in listJoinPan['list']:
		i = listing['startLabel']-1
		startPan = max(min(listing['startId'],len(panneauList)),1)
		endPan = max(min(listing['endId'],len(panneauList)),1)
		for pan in panneauList[(startPan-1):endPan]:
			# All start panneau doesn't count except this list
			condition = (pan.type == "start") & (pan.id in listJoinPan['start'])
			# All end panneau count except this list
			condition = condition | ((pan.type == "end") & (pan.id not in listJoinPan['end']))
			# All current panneau count except this list
			condition = condition | ((pan.type == "current") & (pan.id not in listJoinPan['current']))
			# if ((pan.type == "start") & (pan.id in listJoinPan['start'])) | ((pan.type == "end") & (pan.id not in listJoinPan['end'])) | ((pan.type == "current") & (pan.id not in listJoinPan['current'])):
			if condition:
				i += listing['increment']

			pan.label = str(i)

		if len(panneauList) > 0:
			if panneauList[0].label == '0':
				panneauList[0].label = panneauList[endPan-1].label