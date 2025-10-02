# -*- coding: utf-8 -*-

def getOutput(param):
	output = {}
	output['coupes'] = {}

	output['materiaux'] = param['materiaux']

	output['materiaux']['fctm'] = 0.3*pow(param['materiaux']['beton']['fck'], 2.0/3.0)
	output['materiaux']['fctk005'] = 0.7*output['materiaux']['fctm']
	output['materiaux']['fctd'] = output['materiaux']['fctk005']/1.5
	output['materiaux']['fcteff'] = output['materiaux']['fctm']
	output['materiaux']['Asmin1'] = 0.26*output['materiaux']['fctm']/param['materiaux']['arma']['fyk']
	output['materiaux']['Asmin2'] = 0.4*0.65*output['materiaux']['fctm']/param['materiaux']['arma']['fyk']

	output['materiaux']['phi'] = {}

	for phi in [8,10,12,14,16,20,25,32,40]:
		output['materiaux']['phi'][phi] = {}
		output['materiaux']['phi'][phi]['nom'] = str(phi)

		if phi <= 32:
			output['materiaux']['phi'][phi]['fbd'] = 2.25*output['materiaux']['fctd']
		else:
			output['materiaux']['phi'][phi]['fbd'] = 2.25*output['materiaux']['fctd']*(132.0 - phi)/100.0
		
		output['materiaux']['phi'][phi]['lbrqd'] = phi/4.0*500.0/1.15/output['materiaux']['phi'][phi]['fbd']

		output['materiaux']['phi'][phi]['lbd'] = output['materiaux']['phi'][phi]['lbrqd']/phi
		output['materiaux']['phi'][phi]['l0'] = {}
		output['materiaux']['phi'][phi]['l0']['25'] = output['materiaux']['phi'][phi]['lbrqd']/phi
		output['materiaux']['phi'][phi]['l0']['33'] = output['materiaux']['phi'][phi]['lbrqd']*1.15/phi
		output['materiaux']['phi'][phi]['l0']['50'] = output['materiaux']['phi'][phi]['lbrqd']*1.4/phi
		output['materiaux']['phi'][phi]['l0']['51'] = output['materiaux']['phi'][phi]['lbrqd']*1.5/phi

	return output

