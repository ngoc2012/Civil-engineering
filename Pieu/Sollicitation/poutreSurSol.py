# -*- coding: utf-8 -*-

"""
// Une phase de calcul
function [x, z, w, M, V, FV] = phase(couche, pieux, efforts, el)
				
	D = pieux(1)
	Eb = pieux(2)
	nivinf = pieux(4)
	
	//ks1 = couche(:,5)
//	tolerance = 100000
	
	// EFFORT HORIZONTAL
	Ib = %pi*D^4/64
	Sb = %pi*D*D/4
	
	MTT1 = eye(4)
	
	// Première phase : Calculer les déplacements en tête
	n = size(el,"r")
	c = [0; 0; 0; 0]
	
	for j=1:n
		
		i = n+1-j
		
		// Matrice de transfert d'un élément
		Mx = invmat_MT2(el(i,1),Eb,Ib,el(i,8))
		
		MTT2i = Mx
		
		// MTT1n = 1
		MTT1p = MTT1
		
		MTT1 = MTT1 * Mx * mat_MT1(el(i,1),Eb,Ib,el(i,8))
		
		MTT0i = Mx * mat_MT0(el(i,1),Eb,Ib)
		
		// Sollicitations sur le bout haut d'un tronçon
		Vp = 0 // MN
		Mp = 0 // MN
		
		if el(i,4) > 0 then
			Vp = efforts(el(i,4),3)
			Mp = efforts(el(i,4),4)
		end
			
		Pext = vec_Pext(el(i,1), Eb, Ib, el(i,5), el(i,6))
			
		c = c + MTT1p*MTT0i*[0; 0; Mp; Vp] + MTT1p*MTT2i*Pext
	end
	
	// Effort en tête
	r = inv([MTT1(3,1) MTT1(3,2); MTT1(4,1) MTT1(4,2)])*[-c(3); -c(4)]
	z(1) = r(1)
	w(1) = r(2)
	M(1) = 0
	V(1) = 0
	
	// Effort en pied 
	r = [MTT1(1,1) MTT1(1,2); MTT1(2,1) MTT1(2,2)]*r+[c(1); c(2)]
	zn = r(1)
	wn = r(2)
	
	// Deuxième phase : Recalculer les sollicitations dans les pieux
	for i=1:n
	// Matrice de transfert d'un élément
		Mx = invmat_MT2(el(i,1),Eb,Ib,el(i,8))
		
		MTT2i = Mx
		
		MTT1i = Mx * mat_MT1(el(i,1),Eb,Ib,el(i,8))
		
		MTT0i = Mx * mat_MT0(el(i,1),Eb,Ib)
		
		// Sollicitations sur le bout haut d'un tronçon
		Vp = 0 // MN
		Mp = 0 // MN
		
		if el(i,4) > 0 then
			Vp = efforts(el(i,4),3)
			Mp = efforts(el(i,4),4)
			if i == 1 then
				M(1) = Mp
				V(1) = Vp
			end
		end
		
		Pext = vec_Pext(el(i,1), Eb, Ib, el(i,5), el(i,6))
		
		if i == 1 then
			r = MTT1i*[z(i); w(i); M(i); V(i)] + MTT2i*Pext
		else
			r = MTT1i*[z(i); w(i); M(i); V(i)] + MTT0i*[0; 0; Mp; Vp] + MTT2i*Pext
		end
		
//		z(i+1) = round(r(1)*tolerance)/tolerance
//		w(i+1) = round(r(2)*tolerance)/tolerance
//		M(i+1) = round(r(3)*tolerance)/tolerance
//		V(i+1) = round(r(4)*tolerance)/tolerance
		
		z(i+1) = r(1)
		w(i+1) = r(2)
		M(i+1) = r(3)
		V(i+1) = r(4)
		
		x = [el(:,2); el(n,2)-el(n,1)]
	end

endfunction
"""