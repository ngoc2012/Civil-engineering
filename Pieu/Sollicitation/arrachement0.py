# -*- coding: utf-8 -*-

# function frot = arrachement(couchei, pieux, alpha, gamma_craie, efforts, a,b, def, h_element, gamma_st, gamma_phi, gamma_c, stab)
def arrachement(eleList):	
	# // [L nsup_element i neffort qi1 qi qs ks]
	# el = maillage(couchei, pieux)
	# n_el = size(el,"r")
	
	# //disp(" gamma_craie = " + string(gamma_craie) + " ; alpha = " + string(alpha))
	
	# frot(1,1) = el(1,2)		// Niveau haut
	# frot(1,2) = efforts		// Effort
	
	# // Frottement compté de bas en haut
	# frott(n_el+1,1) = el(n_el,2)-el(n_el,1)	// Niveau haut
	# frott(n_el+1,2) = 0						// Effort
	
	# arrach(1,1) = el(1,2)	// Niveau haut
	# arrach(1,2) = efforts	// Effort
	
	# niv_sup = el(1,2)
	for ele in eleList:
		frot(i+1,1) = el(i,2)-el(i,1)
		frot(i+1,2) = frot(i,2) + %pi*pieux(1)*el(i,1)*couchei(el(i,3),3)/1000/alpha*gamma_craie	// pi * D * qs/1000 / alpha / gamma_craie (MN)
		
		// Frottement compté de bas en haut + arrachement
		frott(n_el+1-i,1) = el(n_el+1-i,2)
		frott(n_el+1-i,2) = frott(n_el+2-i,2) + %pi*pieux(1)*el(n_el+1-i,1)*couchei(el(n_el+1-i,3),3)/1000/alpha*gamma_craie	// pi * D * qs/1000 / alpha / gamma_craie (MN)
	
		arrach(i+1,1) = el(i,2)-el(i,1)	// Niveau base d'élément
		
		niv_inf_a = el(i,2)-el(i,1)
		// Couches de sols depuis TN
		n_sols = 0
		couchea = zeros(1,7)
		for j = 1:size(couchei,"r")
			
			niv_toit = couchei(j,2) + couchei(j,1)
			niv_base = couchei(j,2)
			h = min(niv_sup,niv_toit) - max(niv_inf_a,niv_base)
			if h >= h_element
				n_sols = n_sols + 1
				//					1		2					3				4			 5			6			7
				//					h	Niveau base				gamma'		  phi_cu	    c_cu		phi_eff			c_eff
				//				   (m)		(m)					(t/m3)			°		   (kPa)			°			(kPa)
				couchea(n_sols,:) = [h max(niv_base,niv_inf_a) couchei(j,9) couchei(j,10) couchei(j,11) couchei(j,12) couchei(j,13) ]
			end
		end
		
		eli = maillage(couchei, pieux)
		
		Gpieu = 0
		Gtot = 0
		c_tot = 0
		R1 = pieux(1)/2
		S1 = rectangle_cercle(a,b,R1)
		for j = n_sols:-1:1
			
			if def == 1 then
				phi_a = couchea(j,6)// phi_eff (°)
				coh_a = couchea(j,7)// c_eff (kPa)
			else
				phi_a = couchea(j,4)// phi_cu (°)
				coh_a = couchea(j,5)// c_cu (kPa)
			end
			
			h_tot = couchea(j,1)
			nn = round(h_tot/h_element)
			h = h_tot/nn
			
			for jj = 1:nn
				R0 = R1+h*tan(%pi*phi_a/180)
				S0 = rectangle_cercle(a,b,R0)
				Gtot = Gtot + h*couchea(j,3)/100*(S0 + S1)/2 // (MN)
				c_tot = c_tot + (S0 - S1)*coh_a/1000/tan(%pi*phi_a/180)	// (MN)
				R1 = R0
				S1 = S0
			end
			
			Gpieu = Gpieu + h_tot*(25/1000 - couchea(j,3)/100)*%pi*pieux(1)*pieux(1)/4	// gamma BA = 25kN/m3
		end
		arrach(i+1,2) = arrach(1,2) + Gtot/gamma_phi/gamma_st + c_tot/gamma_c/gamma_st + Gpieu	// pi * D * qs/1000 / alpha / gamma_craie
	end
	
	// Effort normal dans le pieu
	for i=1:n_el
		frot(i+1,2) = min(frot(i+1,2),arrach(i+1,2),0)
	end
	
	// Vérification d'arrachement
	if stab==1 then
		
		isarr = 0
		for i=1:(n_el+1)
			froti(i,1) = arrach(i,1)
			froti(i,2) = -frott(i,2) + (efforts-arrach(i,2)) // Frottement compté de bas en haut + arrachement
			if froti(i,2) > efforts then
				isarr = 1
				disp("Arrachement du pieu au niveau " + string(froti(i,1)) + " avec effort normal en tête" + string(efforts) + ", le frottement latéral =" + string(-frott(i,2)) + "MN, arrachement=" + string(efforts - arrach(i,2)) + "MN soit un total de " + string(froti(i,2)) + "MN(" + string(froti(i,2)/efforts*100) + "%)")
			end
		end 
		
		
		// Niveau d'ancrage souhaité
		if isarr==1 then
			ancrage = frot(n_el+1,1) - (frot(n_el,1)-frot(n_el+1,1))*frot(n_el+1,2)/(frot(n_el,2)-frot(n_el+1,2))
			disp("Niveau ancrage souhaité = " + string(ancrage)) 
		else
			disp("Pas de risque de arrachement")
		end
		
	end
endfunction
