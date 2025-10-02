# -*- coding: utf-8 -*-

def colTxt(param):
	# Exemple:
	# narrow: |*{26}{@{}c@{}|}
	# normal: {|*{26}{c|}}
	# colTxt = r"}{c|}}"
	if "narrow" in param['spec']:
		return r"}{@{}c@{}|}}"
	else:
		return r"}{c|}}"
