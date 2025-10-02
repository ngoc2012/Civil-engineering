# -*- coding: utf-8 -*-

def optiLpieu(pieu, pas = 0.1):
	pieu.getAncrage()
	pieu.getTauxTravail()
	while (pieu.tauxTravail < pieu.tauxMin) & (pieu.inf < pieu.nivAncrageMini):
		pieu.inf += pas
		pieu.portance.inf = pieu.inf
		pieu.getTauxTravail()
	pieu.getAncrage()
	while (pieu.tauxTravail > pieu.tauxMax):
		pieu.inf -= pas
		pieu.portance.inf = pieu.inf
		pieu.getTauxTravail()
	pieu.getCoucheAncrage()