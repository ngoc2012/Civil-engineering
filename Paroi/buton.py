# -*- coding: utf-8 -*-

def pieuxsecant(paroiName, paroiParam, pieuParam):

	R = paroiParam['paroi']['diametre']/2.0 + paroiParam['paroi']['defaut']['implantation'] + paroiParam['paroi']['defaut']['inclinaison']*(paroiParam['paroi']['ASpm'] - paroiParam['paroi']['radier']) + paroiParam['pieu']['diametre']/2.0
	
	print("R =", R)
	import math
	phi = 2.0*math.asin( paroiParam['pieu']['distance']/2.0 / R )

	nPieux = 2*math.ceil(2.0*math.pi/phi)
	
	phi = 2.0*math.pi/nPieux

	data = dict()
	data['type'] = 'PS'
	data['paroi'] = {'D': paroiParam['paroi']['diametre']}
	data['pieux'] = [{'pos': {'x': R*math.sin(phi*i), 'y': R*math.cos(phi*i)}, 'D': paroiParam['pieu']['diametre'] } for i in range(nPieux)]
	data['canvas'] = {
		'x': {
			'max': R + paroiParam['pieu']['diametre']/2.0,
			'min': -R - paroiParam['pieu']['diametre']/2.0
		},
		'y': {
			'max': R + paroiParam['pieu']['diametre']/2.0,
			'min': -R - paroiParam['pieu']['diametre']/2.0
		}
	}
	from Paroi.dxfPS import dxfPS
	filedxf = paroiParam['folder'] + '/' + paroiName + '_pan.dxf'
	# dxfPS(data, filedxf)

	return data