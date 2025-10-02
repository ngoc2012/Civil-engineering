# function [pieux, couchei, el, i_phi, n_bars, 
# d_bars, e_bars, niv_arm_mini, aciers, i_dia, dt_bars, et_bars, i_diat, 
# niv_armt_mini, besoin_arme, niv_compression] = 
# pieux_ini(couche, raideur, h_element, arm_mini, bars, fck, PROFIL, phi, niv_sup, niv_eff, niv_inf, Ebb)
	#		   D(m) E(MPa) Niv,sup(m) Niv,inf(m)
	pieux = [phi Ebb niv_sup niv_inf] 

	#	Nom		Niveau		  qs	n	  ks1 	  pf*	ks2  pl*	gamma'	phi	kpmax	Craie		
	#			(m)			(kPa)(MN/m²) (MPa)  (MN/m²)(MPa)(t/m3)			°			
	couchei = couche_sol(couche, PROFIL, h_element, phi, raideur, niv_sup, niv_eff, niv_inf)
	
	#			Niv,sup(m) Niv,inf(m) p1(MN/m) p2(MN/m)
	pression = [niv_sup niv_inf 0 0]
	
	# [L nsup_element i neffort qi1 qi qs ks]
	el = maillage(couchei, pieux)
	el = pression_ext(el, pression)
	
	
	# ARMATURES LONGITUDINALES
	# Armatures longitudinales minimales
	i_phi = pos(phi,arm_mini(:,1))	# Position de diamètre de pieu initiale
	n_bars = arm_mini(i_phi,4)		# Nombre des barres
	d_bars = arm_mini(i_phi,5)		# Diamètre des barres
	e_bars = arm_mini(i_phi,7)		# Distance du centre de la section au centre des barres
	i_dia = pos(d_bars, bars)		# Position de diamètre de barres initiale
	aciers = [n_bars d_bars e_bars]
	
	niv_arm_mini = 1				# Niveau où les armatures minimales sont valables

	# ARMATURES TRANSVERSALES
	# Armatures transversales minimales
	dt_bars = arm_mini(i_phi,14)	# Diamètre des barres
	et_bars = arm_mini(i_phi,16)	# Espacement des barres
	
	i_diat = pos(dt_bars, bars)		# Position de diamètre de barres initiale
	
	niv_armt_mini = 1				# Niveau où les armatures minimales sont valables
	
	# Niveau besoin d armer
	besoin_arme = zeros(size(el,1)+1,3) == 1;	# Besoin d armer
	
	# Niveau compression s annule
	niv_compression = size(el,1)+1
endfunction

function [M_p, V_p, x_p, z_p, N_p, besoin_arme, niv_compression] = solli_pieu(couchei, pieux, el, h_element, efforts, besoin_arme, distance)
	
	# Calcul des sollicitations horizontales
	disp("Calcul des sollicitations horizontales")
	# Initialement des valeurs
	x_p = el(:,2)
	x_p(length(x_p)+1) = el(length(x_p),2) - el(length(x_p),1)
	M_p = zeros(length(x_p),1); V_p = M_p; z_p = M_p; w_p = M_p; n_boucle = 1
		
	if abs(efforts(3)) > 0.001 | abs(efforts(4)) > 0.001 then
		[M_p, V_p, x_p, z_p, w_p, n_boucle] = sol_structure(couchei, pieux, el, efforts)
	end
	
	[M_pmax, n_M_pmax] = max(M_p)
	
	# Calcul des sollicitations verticales
	disp("Calcul des sollicitations verticales")
	
	
	if abs(efforts(2)) < 0.001 then
		besoin_arme = zeros(size(M_p,1),1) == 1
		N_p(:,2) = zeros(size(M_p,1),1);
		N_p(:,1) = [el(:,2); el(size(el,"r"),2)-el(size(el,"r"),1)];
	elseif efforts(2) < -0.001
		# Pieu en traction
		
		# Phase définitive ou provisoire?
		def = 1 # 1: définitive;	0: provisoire
		gamma_st = 1.4 # 1.4 pour ELU et 1.15 pour ELA
		[N_p, isarr_temp, taux_temp] = arrachement("",couchei, pieux, el, 1, 1, efforts(2), distance, distance, def, h_element, gamma_st, 1, 1, %f)
#		N_p = arrachement("",couchei, pieux, el, 1, 1, efforts(2), distance, distance, def, h_element, gamma_st, 1, 1, %f)
		
		# Niveau effort traction s'annule ou niveau moment s'annule
		besoin_arme(:,1) = besoin_arme(:,1) | N_p(:,2) < -0.001 | abs(M_p) > 0.001 
		
		# Niveau effort traction s'annule
		niv_arme_temp = length(M_p) - (N_p(:,2)< -0.001)'*ones(length(M_p),1)
		niv_arme_temp = min(max(niv_arme_temp,1), length(N_p))
		disp("Pieu en traction, niveau effort traction s annule : " + string(N_p(niv_arme_temp,1)))
		
		# Niveau moment s'annule
		niv_arme_temp = length(M_p) - (M_p < 0.001)'*ones(length(M_p),1)
		niv_arme_temp = min(max(niv_arme_temp,1), length(N_p))
		disp("Niveau moment s annule : " + string(N_p(niv_arme_temp,1)))
		
	else
		# Pieu en compression
		N_p = frottement(couchei, pieux, el, 1, 1)
		for ii = 1:size(N_p,"r")
			N_p(ii,2) = max(efforts(2) - N_p(ii,2), 0)
		end
		
		# Niveau effort compression s'annule
		niv_compression = length(M_p) - (N_p(:,2)==0)'*ones(length(M_p),1)
		disp("Pieu en compression, niveau effort compression s annule : " + string(N_p(niv_compression,1)))
		
		# Niveau où il n'y pas de traction dans la section du béton (excentricité < D/8)
		besoin_arme(:,1) = besoin_arme(:,1) | (round(abs(M_p)*1000)/1000./max(N_p(:,2),0.001)) > (pieux(1)/8)
		
	end
endfunction
