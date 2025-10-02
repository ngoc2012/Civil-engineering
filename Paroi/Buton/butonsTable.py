# -*- coding: utf-8 -*-

from Note.Tex.texTable import texTable

def butonsTable(butonTableNote, projetDir):
    # * ===========================================
    # TODO: tableEffortsButons
    tableEffortsButons = ['label', 'L', 'panneauG', 'panneauD', 'alphaG', 'alphaD', 'eG', 'eD', 'pG'
    , 'pD', 'Kg', 'Kd', 'Ng', 'Nd', 'Fg', 'Fd', 'Fmax', 'Tg', 'Td']
    texTable(butonTableNote, tableEffortsButons, projetDir + 'tableEffortsButons.tex')

