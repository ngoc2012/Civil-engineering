# -*- coding: utf-8 -*-

def kreaSYN(filename):
    import json
    import xmltodict
    with open(filename, "r") as f:
        contents = f.read()
        fileKrea = xmltodict.parse(contents)
        
    outputList = {
        'version': 'ProjectSyntheseResult/version',
        'ELS': 'ProjectSyntheseResult/syntheseELSEcran1/lignesSyntheseELS/LigneResultatELSSynthese',
        'ELU': 'ProjectSyntheseResult/syntheseELUEcran1/lignesResultats/LigneResultELU',
    }

    from Core.Dict.objKeyList import objKeyList
    
    output = dict()
    for key in outputList:
        output[key] = objKeyList(fileKrea, outputList[key])

    output['deplacementEnTete'] = 0.0
    output['deplacementMax'] = 0.0
    
    for i in range(len(output['ELS'])):
        output['deplacementEnTete'] = max(output['deplacementEnTete'], float(output['ELS'][i]["deplacementEnTete"]))
        output['deplacementMax'] = max(output['deplacementMax'], float(output['ELS'][i]["deplacementMax"]))
    
    output['butee'] = 0.0
    output['kranz'] = 0.0

    
    for i in range(len(output['ELU'])):
        output['butee'] = max(output['butee'], float(output['ELU'][i]["MISSButeeMobiliseeBtd"])/float(output['ELU'][i]["MISSButeeMobilisableBmd"]))

        if float(output['ELU'][i]["MISSButeeMobiliseeBtd"]) > float(output['ELU'][i]["MISSButeeMobilisableBmd"]):
            print("phase" + str(i+1), output['ELU'][i]["MISSButeeMobiliseeBtd"], output['ELU'][i]["MISSButeeMobilisableBmd"], " => Erreur de butée")

        if output['ELU'][i]["lignesResultatsKranz"] != None:
            # print(output['ELU'][i]["lignesResultatsKranz"])
            # print(output['ELU'][i]["lignesResultatsKranz"]["LigneResultKranz"])
            if isinstance(output['ELU'][i]["lignesResultatsKranz"]["LigneResultKranz"],list):
                for j in range(len(output['ELU'][i]["lignesResultatsKranz"]["LigneResultKranz"])):
                    if float(output['ELU'][i]["lignesResultatsKranz"]["LigneResultKranz"][j]["EffortDeReference"]) > float(output['ELU'][i]["lignesResultatsKranz"]["LigneResultKranz"][j]["EffortDestabilisant"]):
                        print("phase" + str(i+1), output['ELU'][i]["lignesResultatsKranz"]["LigneResultKranz"][j]["EffortDestabilisant"], output['ELU'][i]["lignesResultatsKranz"]["LigneResultKranz"][j]["EffortDeReference"], " => Erreur de Kranz")

                    output['kranz'] = max(output['kranz'], float(output['ELU'][i]["lignesResultatsKranz"]["LigneResultKranz"][j]["EffortDeReference"]) / float(output['ELU'][i]["lignesResultatsKranz"]["LigneResultKranz"][j]["EffortDestabilisant"]))
            else:
                if float(output['ELU'][i]["lignesResultatsKranz"]["LigneResultKranz"]["EffortDeReference"]) > float(output['ELU'][i]["lignesResultatsKranz"]["LigneResultKranz"]["EffortDestabilisant"]):
                     print("phase" + str(i+1), output['ELU'][i]["lignesResultatsKranz"]["LigneResultKranz"]["EffortDestabilisant"], output['ELU'][i]["lignesResultatsKranz"]["LigneResultKranz"]["EffortDeReference"], " => Erreur de Kranz")

                output['kranz'] = max(output['kranz'], float(output['ELU'][i]["lignesResultatsKranz"]["LigneResultKranz"]["EffortDeReference"]) / float(output['ELU'][i]["lignesResultatsKranz"]["LigneResultKranz"]["EffortDestabilisant"]))

    return output
