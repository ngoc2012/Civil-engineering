# -*- coding: utf-8 -*-

def table2ODS(filename, obj, values=None, roundVal = []):
    from Core.attr.getChildAttr import getChildAttr
	
    from collections import OrderedDict
    data = OrderedDict()

    

    for sheet in values:
    	# Scalar values
    	columns = values[sheet]
    	# __class__.__name__
    	table = []
    	table[:] = []
    	# Number of rows
    	rows = getattr(obj, sheet)
    	table.append([])
    	for row in rows:
    		table.append([])
        
        # * ==========================================
        # TODO: Get scalar columns
    	for col in columns['scalar']:
    		text = col.split('.')
    		table[0].append(text[len(text)-1])
    		i = 0
    		for row in rows:
    			i += 1
    			val = getChildAttr(row, col)
    			# Check if the value must be round
    			for roundV in roundVal:
    				if text[len(text)-1] in roundV['attrList']:
    					val = round(val, roundV['round'])
    			table[i].append(val)

        # * ==========================================
        # TODO: Get array columns
    	for col in columns['array']:
    		attrList = getChildAttr(rows[0], col['array'])
    		startInd = col['startInd'] - 1
    		if col['endInd'] == 'end':
    			endIndice = len(attrList)
    		else:
    			endIndice = col['endInd']
    		i = 0
    		for attr in attrList[startInd:endIndice]:
    			indice = ""
    			i += 1
    			if len(col['indice']) == 0:
    				indice = str(i)
    			else:
    				for ind in col['indice']:
    					indice += getChildAttr(attr, ind) + "|"
    				indice = indice[0:len(indice)-1]	# Eliminate last "|"
    			table[0].append(col['prefixe'] + col['attr'] + "[" + indice + "]")
    
    		i = 0
    		for row in rows:
    			i += 1
    			attrList = getChildAttr(row, col['array'])
    			for attr in attrList[startInd:endIndice]:
    				val = getChildAttr(attr, col['attr'])
    				# Check if the value must be round
    				for roundV in roundVal:
    					if col['attr'] in roundV['attrList']:
    						val = round(val, roundV['round'])
    				table[i].append(val)
    	data.update({sheet: table})

    from pyexcel_ods import save_data
    save_data(filename, data)