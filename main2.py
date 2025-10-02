import dash
import dash_core_components as dcc
import dash_html_components as html
from dash.dependencies import Input, Output, State
folder = "/home/hang/Documents/SIMPLON/ProjetFinAnnée/ClientQuitteBank/"
# folder = "D:/ClientQuitteBank/"
app = dash.Dash(__name__, suppress_callback_exceptions=True)
app.layout = html.Div([
    dcc.Location(id='url', refresh=False),
    html.Div(id='page-content')
])

# ==================================================================================
# Home page
index_page = html.Div([
    html.H1("Page d'acceuil"),
    dcc.Link('Update data', href='/update')," | ",
    dcc.Link('Data Visualisation', href='/dataviz'),
    " | ",
    dcc.Link('Model', href='/model'),
])

# ==================================================================================
# Update data
dataList = ["ts_pph", "ts_clo_pph", "ts_cnt_pph", "ts_clo_cnt_pph", "ts_pdt_pph", "ts_clo_pdt_pph"]
data_selected = None

def mergeData(dataName, filename):
    # 1. Connect dataOrigine
    import sqlite3
    txt = [html.Div("New data file: " + filename)]
    print(folder + 'dataHang/originalData/' + dataName + '.db')
    cnx = sqlite3.connect(folder + 'dataHang/originalData/' + dataName + '.db')
    
    # 2. Connect dataNew
    c = cnx.cursor()
    print('ATTACH "'+ folder + 'dataHang/' + filename + '" as ' + filename.split('.')[0])
    c.execute('ATTACH "'+ folder + 'dataHang/' + filename + '" as ' + filename.split('.')[0])
   
    print('SELECT COUNT(*) FROM ' + dataName)
    c.execute('SELECT COUNT(*) FROM ' + dataName)
    txt0 = "Anciene table " + dataName + " : " + str(c.fetchone()[0])
    txt.append(html.Div(txt0))
    print(txt0)
    # 3. Copy 1 table de Data origine, if exist, delete
    try:
        print('create table ' + dataName + '1 as select * from ' + dataName + ';')
        c.execute('create table ' + dataName + '1 as select * from ' + dataName + ';')
    except:
        print('Table ' + dataName + '1 already exist')
        # txt.append(html.Div('Table ' + dataName + '1 already exist'))
        print('DELETE FROM ' + dataName + '1;')
        c.execute('DELETE FROM ' + dataName + '1;')
        print('We have deleted', c.rowcount, 'records from the table ' + dataName + '1;')
        cnx.commit()
        print('insert into ' + dataName + '1 select * from ' + dataName + ';')
        c.execute('insert into ' + dataName + '1 select * from ' + dataName + ';')

    # 4.Label dans new data qui est newTable
    newTable = filename.split('.')[0] + '.' + dataName.upper() 
    if "clo" in filename.split('.')[0].lower():
        Label = "2"
    else:
        Label = "1"

    
    try:
        print('ALTER TABLE ' + newTable + ' ADD COLUMN Label INT DEFAULT ' + Label + ';')
        c.execute('ALTER TABLE ' + newTable + ' ADD COLUMN Label INT DEFAULT ' + Label + ';')
    except:
        print ("Label in table " + newTable + " already added")

    txt.append(html.Div("Label " + Label + " a été ajouté dans la table " + newTable))

    # 5. Insérer nouvelles data
    print('insert into ' + dataName + '1 select * from ' + newTable + ';')
    c.execute('insert into ' + dataName + '1 select * from ' + newTable + ';')
    print('insert into ' + dataName + '1 select * from ' + newTable + ';')
    c.execute('insert into ' + dataName + '1 select * from ' + newTable + ';')
    print('SELECT COUNT(*) FROM ' + dataName + '1')
    c.execute('SELECT COUNT(*) FROM ' + dataName + '1')
    txt0 = "Nouvelle table avant filtre: " + dataName + "1 : " + str(c.fetchone()[0])
    txt.append(html.Div(txt0))
    print(txt0)


    # 6. Effacer doublon
    try:
        c.execute('create table ' + dataName +  '2 as select DISTINCT * from ' + dataName + '1;')
    except:
        print('Table ' + dataName + '2 already exist')
        # txt.append(html.Div('Table ' + dataName +  '2 already exist'))
        c.execute('DELETE FROM ' + dataName +  '2;')
        print('We have deleted', c.rowcount, 'records from the table ' + dataName +  '2')
        cnx.commit()
        c.execute('insert into ' + dataName +  '2 select DISTINCT * from ' + dataName + '1;')

    print('SELECT COUNT(*) FROM ' + dataName +  '2')
    c.execute('SELECT COUNT(*) FROM ' + dataName +  '2')

    txt0 = "Nouvelle table après filtre: " + dataName +  "2 : " + str(c.fetchone()[0])
    txt.append(html.Div(txt0))
    txt.append(html.Div('------------------------------'))
    print(txt0)

    cnx.close()
    return txt

@app.callback(
    Output("update-output", "children"),
    [Input("upload-data", "filename")]
)
def update_output(uploaded_filenames):
    print("data_selected:", data_selected)
    # s'il y a 1 newData est choisi, fonction mergeData va activer
    if uploaded_filenames is not None:
        return mergeData(data_selected, uploaded_filenames)
    else:
        return "No files yet!"
# Créer deux Div pour update Data
update_data = html.Div([
    dcc.Link("Page d'acceuil", href='/'),
    html.H1('Update Data'),
    dcc.Dropdown(
        id='data-list',
        options=[ # co bn element trong datalist thi co bay nhieu dict ("label":data.upper(), "value": data)
            {"label": data.upper(), "value": data} for data in dataList
        ],
        value='ts_pph',
        clearable=False
    ),
    html.Div(id="data-selected"),
    dcc.Upload(
        id="upload-data",
        children=html.Div([
            html.Button('Update')
            ]),
        multiple=False,
    ),
    html.Div(id="update-output")
])

@app.callback(
    Output("data-selected", "children"),
    [Input('data-list', 'value')])
def update_data_selected(value):
    global data_selected
    data_selected = value
    return "Data selected: " + value

# ==================================================================================
# Data Visualisation
data_viz_layout = html.Div([
    dcc.Link("Page d'acceuil", href='/'),
    html.H1('Data Visualisation'),
    dcc.Link("Analyse en fonction d'âge du client", href='/dataviz/analyse_age'),
    " | ",
    dcc.Link("Analyse en fonction de groupe du client", href='/dataviz/analyse_groupe'),
    " | ",
    dcc.Link("Analyse en fonction d'âge et d'ancienneté du client qui reste", href='/dataviz/analyse_age_anciennete_r'),
    " | ",
    dcc.Link("Analyse en fonction d'âge et d'ancienneté du client qui part", href='/dataviz/analyse_age_anciennete_p'),
])

import json
# jason load: convert txt to dict
with open("./barchar1var.json", encoding='utf-8') as data_file:
    barchar1var = json.load(data_file)

analyse_groupe = html.Div( children=[
    html.H1("Page d'acceuil"),
    dcc.Link('Data Visualisation', href='/dataviz'),
    html.Div(children='Analyse des clients en fonction de code de groupe de client stabilisé'),
    dcc.Graph(
        id='Graph1',
        figure={
            'data': [
                {'x': barchar1var["client_stab_r"]["x"], 'y': barchar1var["client_stab_r"]["y"], 'type': 'bar', 'name': 'Restant'},
                {'x': barchar1var["client_stab_p"]["x"], 'y': barchar1var["client_stab_p"]["y"], 'type': 'bar', 'name': 'Partant'}

            ],
            'layout':{'yaxis' : dict(range=[0,6000000])}
            }
    )
])

analyse_age = html.Div( children=[
    html.H1("Page d'acceuil"),
    dcc.Link('Data Visualisation', href='/dataviz'),
    html.Div(children='Analyse des clients en fonction d age de client'),
    dcc.Graph(
        id='Graph2',
        figure={
            'data': [
                {'x': barchar1var["age_clt_r"]["x"], 'y': barchar1var["age_clt_r"]["y"], 'type': 'bar', 'name': 'Restant'},
                {'x': barchar1var["age_clt_p"]["x"], 'y': barchar1var["age_clt_p"]["y"], 'type': 'bar', 'name': 'Partant'}

            ],
            'layout':{'yaxis': dict(range=[0,400000])}
            }
    )
])

with open("./scatter2var.json", encoding='utf-8') as data_file:
    scatter2var = json.load(data_file)

import plotly.express as px
fig1 = px.scatter(scatter2var["age_ancien_clt_r"], x="x", y="y", color="color",template="plotly_dark")
fig1.update_traces(marker=dict(size=12,
                              line=dict(width=2,
                                        color='DarkSlateGrey')),
                  selector=dict(mode='markers'))

analyse_age_anciennete_r = html.Div([
    dcc.Link("Page d'acceuil", href='/'),
    " | ",
    dcc.Link('Data Visualisation', href='/dataviz'),
    html.H1("Analyse en fonction d'âge et d'ancienneté du client qui reste"),
    dcc.Graph(
        id='analyse_age_anciennete_r',
        figure=fig1
    ),
])

fig2 = px.scatter(scatter2var["age_ancien_clt_p"], x="x", y="y", color="color",template="plotly_dark")
fig2.update_traces(marker=dict(size=12,
                              line=dict(width=2,
                                        color='DarkSlateGrey')),
                  selector=dict(mode='markers'))

analyse_age_anciennete_p = html.Div([
    dcc.Link("Page d'acceuil", href='/'),
    " | ",
    dcc.Link('Data Visualisation', href='/dataviz'),
    html.H1("Analyse en fonction d'âge et d'ancienneté du client qui part"),
    dcc.Graph(
        id='analyse_age_anciennete_p',
        figure=fig2
    ),
])

# ==================================================================================
# Model
columns= ['LABEL', 'ID_PRS', 'ID_PRS_SEC', 'AGE_PPH', 'CD_GRP_CLI_STB',
    'CD_PRF_POS', 'CD_STA_GRP_CLI_STB', 'ANC_PPH_FIN_PER',
    'CD_CNT_TYP', 'DT_OUV_CNT', 'CD_MOT_OUV', 'SRF_FNC_INST',
    'MOY_MNT_TOT_MVT_CRE_ANN_GLI', 'MNT_ENC_GAM_ASR_VIE',
    'MNT_ENC_GAM_EPA_DISP', 'MNT_ENC_GAM_EPA_NON_DISP',
    'MNT_ENC_GAM_VLR_MOB', 'NBR_PSS_ASR_VIE_PEP', 'NBR_PSS_EPA_DISP',
    'NBR_PSS_PRETS_IMMO', 'NBR_PSS_PREV', 'NBR_PSS_PROJET_LOG',
    'NBR_PSS_VLR_MOB']

features = ['ID_PRS_SEC', 'AGE_PPH', 'CD_GRP_CLI_STB', 'CD_PRF_POS', 'CD_STA_GRP_CLI_STB', 'ANC_PPH_FIN_PER', 'CD_CNT_TYP', 'DT_OUV_CNT', 'CD_MOT_OUV', 'SRF_FNC_INST', 'MOY_MNT_TOT_MVT_CRE_ANN_GLI', 'MNT_ENC_GAM_ASR_VIE', 'MNT_ENC_GAM_EPA_DISP', 'MNT_ENC_GAM_EPA_NON_DISP', 'MNT_ENC_GAM_VLR_MOB', 'NBR_PSS_ASR_VIE_PEP', 'NBR_PSS_EPA_DISP', 'NBR_PSS_PRETS_IMMO', 'NBR_PSS_PREV', 'NBR_PSS_PROJET_LOG', 'NBR_PSS_VLR_MOB']

CD_GRP_CLI_STB_INDEX = ["Enfants", "Etudiants à flux", "Etudiants à flux modéré", "Etudiants à stock", "Etudiants à stock modéré", "Etudiants à grand public", "Jeunes actifs à flux", "Jeunes actifs à flux modéré","Jeunes actifs à stock","Jeunes actifs à stock modéré", "Jeunes actifs à grand public","Jeunes Familles à flux", "Jeunes Familles à flux modéré","Jeunes Familles à stock", "Jeunes Familles à stock modéré","Jeunes Familles à grand public","Familles installées à flux", "Familles installées à flux modéré", "Familles installées à stock", "Familles installées à stock modéré", "Familles installées à grand public", "Jeunes seniors à flux","Jeunes seniors à flux modéré", "Jeunes seniors à stock", "Jeunes seniors à stock modéré","Jeunes seniors à grand public", "Seniors plus à flux", "Seniors plus à flux modéré","Seniors plus à stock", "Seniors plus à stock modéré","Seniors plus à grand public","Décédés"] 

CD_MOT_OUV_INDEX = ['Transfert interne', 'Transfert entrant', 'Ex trésor public', 'Succession']

CD_PRF_POS_INDEX = {
    "7": "Décédés",
    "A": "Enfants",
    "B": "Gestion de trésorerie 25-29 ans",
    "C": "Gestion de trésorerie 30-55 ans",
    "D": "Gestion de trésorerie 56 ans et plus",
    "E": "Distanciés 25-29 ans",
    "F": "Distanciés 30-55 ans",
    "G": "Distanciés 56 ans et plus",
    "H": "Jeunes Etudiants",
    "I": "Jeunes en phase d'équipement",
    "J": "Jeunes en constitution de patrimoine", 
    "K": "30-55 ans : Banque Secondaire Placements",
    "L": "30-55 ans : Banque principale Argent au Quotidien",
    "M": "30-55 ans : Banque principale En phase d'équipement",
    "N": "30-55 ans : Banque principale En optimisation de patrimoine",
    "O": "30-55 ans : Banque principale Patrimoniaux",
    "P": "56 ans et + : Banque Secondaire Placements",
    "Q": "56 ans et + : Banque principale Argent au Quotidien",
    "R": "56 ans et + : Banque principale Diversification de l'équipement",
    "S": "56 ans et + : Banque principale Optimisation du patrimoine",
    "T": "55-73 ans : Banque principale Patrimoniaux",
    "U": "74 ans et + : Banque principale Patrimoniaux",
    "W": "Personnes morales",
    "X": "Succession",
    "Z": "Nouveau client à La Poste"
}

codes = {
    'LABEL'                          :'Label dans data',
    'ID_PRS'                         :'Identifiant personne',
    'ID_PRS_SEC'                     :'Identifiant personne secondaire',
    'AGE_PPH'                        :'Age de la personne',
    'CD_GRP_CLI_STB'                 :'Code du groupe client stabilisé',
    'CD_PRF_POS'                     :'Code Profil de la Poste',
    'CD_STA_GRP_CLI_STB'             :'Code du statut client stabilisé',
    'ANC_PPH_FIN_PER'                :'Ancienneté de la personne en tant que client à fin de mois',
    'LABEL'                          :'Label',
    'CD_CNT_TYP'                     :'La variante produit de base de type composé, enveloppe et offre',
    'DT_OUV_CNT'                     :'Date de saisie du contrat, différente de la date de signature',
    'CD_MOT_OUV'                     :"Code du motif de l'ouverture du contrat",
    'SRF_FNC_INST'                   :'Surface Financière Instantanée',
    'MOY_MNT_TOT_MVT_CRE_ANN_GLI'    :'Moyenne des montants totaux des mouvements créditeurs de chaque période, sur une année glissante',
    'MNT_ENC_GAM_ASR_VIE'            :"Montant de l'encours sur la gamme assurance vie",
    'MNT_ENC_GAM_EPA_DISP'           :"Montant de l'encours sur la gamme épargne disponible",
    'MNT_ENC_GAM_EPA_NON_DISP'       :"Montant de l'encours sur la gamme épargne non disponible",
    'MNT_ENC_GAM_VLR_MOB'            :"Montant de l'encours sur la gamme valeurs mobilières",
    'NBR_PSS_ASR_VIE_PEP'            :"Nombre de contrats de type assurance vie et plan épargne populaire détenus par le client",
    'NBR_PSS_EPA_DISP'               :"Nombre de produits détenus dans la gamme de produits Epargne Disponible",
    'NBR_PSS_PRETS_IMMO'             :"Nombre de produits détenus dans la gamme de produits Prêts Immobiliers ",
    'NBR_PSS_PREV'                   :"Nombre de produits détenus dans la gamme de produits Prévoyance ",
    'NBR_PSS_PROJET_LOG'             :"Nombre de produits détenus dans la gamme de produits Projet Logement ",
    'NBR_PSS_VLR_MOB'                :"Nombre de produits détenus dans la gamme de produits Valeurs Mobilières"
}

# Get data sample from csv file
dataTest = []
with open(folder + 'dataHang/dataTest2.csv', encoding='utf-8') as f:
    i = 0
    for line in f:
        i += 1
        line0 = line[:(len(line)-1)].split(',') ##?
        if i==1:
            columnsCsv = line0
        else:
            dataTest.append({
                columnsCsv[j]: d for j, d in enumerate(line0)
            })

# print(dataTest[0])
print("We have {} samples to check".format(len(dataTest)))

# Index initial
index = 0
layout = []
for c in columns: 
    layout.append(c)
    layout.append(dcc.Input(
        id=c,
        type="text",
        placeholder=c,
        value=dataTest[index][c], ##??
        style={"margin-left": "15px"}
    ))
    # append cac chu thich cua tung cot
    layout.append(html.Span(id=c+"_value"))
    layout.append(html.Br())
    layout.append(html.Div(codes[c], style={'color': 'blue', 'fontStyle': 'italic', 'fontSize': 14}))
    layout.append(html.Br())
    
    
model_layout = html.Div([
    dcc.Link("Page d'acceuil", href='/'),
    html.H1('Model'),
    dcc.Input(
        id="data-input-index",
        type="text",
        placeholder=1,
        value=1,
        style={"margin-left": "15px"}
    ),
    html.Button('Update', id='update-data-input', n_clicks=0),
    html.Button('Submit', id='submit-val', n_clicks=0),
    html.Div(id='predict-output'),
    html.Br()
    ] + layout
)

@app.callback(
    [Output(c, 'value') for c in columns] + [Output(c+"_value", 'children') for c in columns],
    [Input('update-data-input', 'n_clicks')],
    [State('data-input-index', 'value')]
    )
def update_data_input(n_clicks, index0):
    global index
    index = int(index0)-1

    # Ajout plus d'explications des valeurs
    txt_value = []
    for c in columns:
        if c == "CD_GRP_CLI_STB":
            try:
                txt_value.append(" (" + CD_GRP_CLI_STB_INDEX[int(dataTest[int(index0)-1][c])] + ")")
            except:
                txt_value.append("")
        else:
            txt_value.append("")

    return [dataTest[int(index0)-1][c] for c in columns] + txt_value

import pickle
with open(folder + f'Model/Model2.pkl', 'rb') as f:
    model = pickle.load(f)

types0 = {
    'LABEL'                          :'int64',
    'ID_PRS'                         :'float64',
    'ID_PRS_SEC'                     :'float64',
    'AGE_PPH'                        :'float64',
    'CD_GRP_CLI_STB'                 : 'int64',
    'CD_PRF_POS'                     : 'int64',
    'CD_STA_GRP_CLI_STB'             : 'int64',
    'ANC_PPH_FIN_PER'                :'float64',
    'CD_CNT_TYP'                     : 'int64',
    'DT_OUV_CNT'                     :'float64',
    'CD_MOT_OUV'                     :'float64',
    'SRF_FNC_INST'                   :'float64',
    'MOY_MNT_TOT_MVT_CRE_ANN_GLI'    :'float64',
    'MNT_ENC_GAM_ASR_VIE'            :'float64',
    'MNT_ENC_GAM_EPA_DISP'           :'float64',
    'MNT_ENC_GAM_EPA_NON_DISP'       :'float64',
    'MNT_ENC_GAM_VLR_MOB'            :'float64',
    'NBR_PSS_ASR_VIE_PEP'            :'float64',
    'NBR_PSS_EPA_DISP'               :'float64',
    'NBR_PSS_PRETS_IMMO'             :'float64',
    'NBR_PSS_PREV'                   :'float64',
    'NBR_PSS_PROJET_LOG'             :'float64',
    'NBR_PSS_VLR_MOB'                :'float64',
}

@app.callback(
    Output('predict-output', 'children'),
    [Input('submit-val', 'n_clicks')],
    [State(c, 'value') for c in columns]
    )
def submit_output(n_clicks, LABEL, ID_PRS, ID_PRS_SEC, AGE_PPH, CD_GRP_CLI_STB,
    CD_PRF_POS, CD_STA_GRP_CLI_STB, ANC_PPH_FIN_PER,
    CD_CNT_TYP, DT_OUV_CNT, CD_MOT_OUV, SRF_FNC_INST,
    MOY_MNT_TOT_MVT_CRE_ANN_GLI, MNT_ENC_GAM_ASR_VIE,
    MNT_ENC_GAM_EPA_DISP, MNT_ENC_GAM_EPA_NON_DISP,
    MNT_ENC_GAM_VLR_MOB, NBR_PSS_ASR_VIE_PEP, NBR_PSS_EPA_DISP,
    NBR_PSS_PRETS_IMMO, NBR_PSS_PREV, NBR_PSS_PROJET_LOG,
    NBR_PSS_VLR_MOB):
    
    prediction = 0
    if n_clicks > 0:

        values0 = {
            'LABEL'                          :int(LABEL),
            'ID_PRS'                         :float(ID_PRS),
            'ID_PRS_SEC'                     :float(ID_PRS_SEC),
            'AGE_PPH'                        :float(AGE_PPH),
            'CD_GRP_CLI_STB'                 :int(CD_GRP_CLI_STB),
            'CD_PRF_POS'                     :int(CD_PRF_POS),
            'CD_STA_GRP_CLI_STB'             :int(CD_STA_GRP_CLI_STB),
            'ANC_PPH_FIN_PER'                :float(ANC_PPH_FIN_PER),
            'CD_CNT_TYP'                     :int(CD_CNT_TYP),
            'DT_OUV_CNT'                     :float(DT_OUV_CNT),
            'CD_MOT_OUV'                     :float(CD_MOT_OUV),
            'SRF_FNC_INST'                   :float(SRF_FNC_INST),
            'MOY_MNT_TOT_MVT_CRE_ANN_GLI'    :float(MOY_MNT_TOT_MVT_CRE_ANN_GLI),
            'MNT_ENC_GAM_ASR_VIE'            :float(MNT_ENC_GAM_ASR_VIE),
            'MNT_ENC_GAM_EPA_DISP'           :float(MNT_ENC_GAM_EPA_DISP),
            'MNT_ENC_GAM_EPA_NON_DISP'       :float(MNT_ENC_GAM_EPA_NON_DISP),
            'MNT_ENC_GAM_VLR_MOB'            :float(MNT_ENC_GAM_VLR_MOB),
            'NBR_PSS_ASR_VIE_PEP'            :float(NBR_PSS_ASR_VIE_PEP),
            'NBR_PSS_EPA_DISP'               :float(NBR_PSS_EPA_DISP),
            'NBR_PSS_PRETS_IMMO'             :float(NBR_PSS_PRETS_IMMO),
            'NBR_PSS_PREV'                   :float(NBR_PSS_PREV),
            'NBR_PSS_PROJET_LOG'             :float(NBR_PSS_PROJET_LOG),
            'NBR_PSS_VLR_MOB'                :float(NBR_PSS_VLR_MOB),
        }

        import pandas as pd
        df = pd.DataFrame({
            k: pd.Series([values0[k]], dtype=v) for k, v in types0.items()
        })

        print(df[features].values[[0]])
        prediction = model.predict(df[features].values[[0]])[0]
        print(prediction)

    return '{} times, prediction: {}, label: {}'.format(n_clicks, prediction, dataTest[index]['LABEL'])


# Update the index
@app.callback(Output('page-content', 'children'),
              [Input('url', 'pathname')])
def display_page(pathname):
    if pathname == '/update':
        return update_data
    if pathname == '/dataviz':
        return data_viz_layout
    if pathname == '/dataviz/analyse_age':
        return analyse_age
    if pathname == '/dataviz/analyse_groupe':
        return analyse_groupe
    if pathname == '/dataviz/analyse_age_anciennete_r':
        return analyse_age_anciennete_r
    if pathname == '/dataviz/analyse_age_anciennete_p':
        return analyse_age_anciennete_p
    elif pathname == '/model':
        return model_layout
    else:
        return index_page
    # You could also return a 404 "URL not found" page here


if __name__ == '__main__':
    app.run_server(debug=True)