# -*- coding: utf-8 -*-

from copy import deepcopy

import FreeCAD

from Geometre.core import angleRotation

from Paroi.edge import edge
from Paroi.panneau import panneau
from Paroi.cage import cage

def getEdgeList(paroi, id, startPoint, endPoint):
	newEdge = edge({
		'id': id,
		'ASpm': paroi.ASpm,
		'AIpm': paroi.AIpm,
		'epaisseur': paroi.epaisseur,
		'enrobage': paroi.enrobage,
		'fondation': deepcopy(paroi.fondation),
		'startChild': panneau({
			'type': "start",
			'ASpm': paroi.ASpm,
			'AIpm': paroi.AIpm,
			'epaisseur': paroi.epaisseur,
			'enrobage': paroi.enrobage,
			'rotZ': angleRotation(startPoint, endPoint),
			'vector': FreeCAD.Vector(endPoint.x-startPoint.x, endPoint.y-startPoint.y, 0),
			'parentId': id,
			'portance': paroi.portance,
			'fondation': deepcopy(paroi.fondation),
			'startChild': cage({
				'length': 0.0,
				'type': "start",
				'ASpm': paroi.ASpm,
				'AIpm': paroi.AIpm,
				'epaisseur': paroi.epaisseur - 2*paroi.enrobage/100,
				'enrobage': paroi.enrobage,
				'rotZ': angleRotation(startPoint, endPoint),
				'vector': FreeCAD.Vector(endPoint.x-startPoint.x, endPoint.y-startPoint.y, 0),
			}),
			'endChild': cage({
				'length': 0.0,
				'type': "end",
				'ASpm': paroi.ASpm,
				'AIpm': paroi.AIpm,
				'epaisseur': paroi.epaisseur - 2*paroi.enrobage/100,
				'enrobage': paroi.enrobage,
				'rotZ': angleRotation(startPoint, endPoint),
				'vector': FreeCAD.Vector(endPoint.x-startPoint.x, endPoint.y-startPoint.y, 0),
			})
			}),
		'endChild': panneau({
			'type': "end",
			'ASpm': paroi.ASpm,
			'AIpm': paroi.AIpm,
			'epaisseur': paroi.epaisseur,
			'enrobage': paroi.enrobage,
			'rotZ': angleRotation(startPoint, endPoint),
			'vector': FreeCAD.Vector(endPoint.x-startPoint.x, endPoint.y-startPoint.y, 0),
			'parentId': id,
			'portance': paroi.portance,
			'fondation': deepcopy(paroi.fondation),
			'startChild': cage({
				'length': 0.0,
				'type': "start",
				'ASpm': paroi.ASpm,
				'AIpm': paroi.AIpm,
				'epaisseur': paroi.epaisseur - 2*paroi.enrobage/100,
				'enrobage': paroi.enrobage,
				'rotZ': angleRotation(startPoint, endPoint),
				'vector': FreeCAD.Vector(endPoint.x-startPoint.x, endPoint.y-startPoint.y, 0),
			}),
			'endChild': cage({
				'length': 0.0,
				'type': "end",
				'ASpm': paroi.ASpm,
				'AIpm': paroi.AIpm,
				'epaisseur': paroi.epaisseur - 2*paroi.enrobage/100,
				'enrobage': paroi.enrobage,
				'rotZ': angleRotation(startPoint, endPoint),
				'vector': FreeCAD.Vector(endPoint.x-startPoint.x, endPoint.y-startPoint.y, 0),
			})
			}),
		'rotZ': angleRotation(startPoint, endPoint),
		'portance': paroi.portance,
	})
	newEdge.start.x = startPoint.x
	newEdge.start.y = startPoint.y
	newEdge.end.x = endPoint.x
	newEdge.end.y = endPoint.y
	newEdge.getLength()
	paroi.childrenList.append(newEdge)