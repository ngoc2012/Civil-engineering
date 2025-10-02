# -*- coding: utf8 -*-


# * =====================================
# TODO: MAILLAGE VERTICAL DES PIEUX SUIVANT LES COUCHES
def mailleCouche(pieu):
	import math
	from Pieu.Sollicitation.element import element

	eleList = []
	# print(pieu.coucheList)
	# print('Pieu/Sollicitation/maillage', pieu.sup, pieu.inf)
	TN = pieu.coucheList[0].sup
	newCouche = []
	if (pieu.sup > pieu.coucheList[0].sup):
		print('Pieu/Sollicitation/maillage: Attention niveau supérieur du pieu est plus au haut que les couches définies', pieu.sup, TN)
	
		from Geotech.couche import couche
		newCouche.append(couche({
			'sup': pieu.sup,
			'inf': TN
		}))
		newCouche[-1].getKf(pieu)
		# print('Pieu/Sollicitation/maillage', newCouche[-1].kf)
		# print('Pieu/Sollicitation/maillage', newCouche[-1].palier)

	for couche in (newCouche + pieu.coucheList):
		# print('Pieu/Sollicitation/maillage/couche', couche.sup, couche.inf)
		if couche.inf < pieu.sup:
			supCouche = min(pieu.sup, couche.sup)
			infCouche = max(pieu.inf, couche.inf)
			h = supCouche - infCouche
			if h > 0.0:
				maille = math.ceil(h/pieu.mailleNiveau)
				he = h/maille
				for i in range(int(maille)):
					sup = supCouche - i*he
					inf = supCouche - (i+1)*he

					# * ==============================================================
					# TODO: Coefficient de réduction près de la surface du sol
					khCoef = 1.0
					if pieu.horz['redSurf']:
						if couche.coherent:
							zc = 2.0*pieu.B
						else:
							zc = 4.0*pieu.B
						z = min(pieu.sup, TN) - (sup/2.0 + inf/2.0)
						if z < 0:
							khCoef = 0.0
						elif z < zc:
							khCoef = 0.5*(1 + z/zc)
					
					# print he, sup, inf
					newEle = element({
						'L': he,
						'couche': couche,
						'pieu': pieu,
						'khCoef': khCoef,
					})
					newEle.etatSup.niveau = sup
					newEle.etatInf.niveau = inf
					# newEle.etatSup.z = sup
					# newEle.etatInf.z = inf
					eleList.append(newEle)
	# print(eleList)
	return eleList
	# return eleList

# def maillePression(eleList, pression = {'sup': 1.0, 'inf': 0.0, 'qSup': 0.0, 'qInf': 0.0}, cumul = False):
# 	for ele in eleList:
# 		if ele

# function element = maillage(couche, pieux)
    # nsup_pieux = pieux(3)
    # ninf_pieux = pieux(4)

    # nsup_element = nsup_pieux
    
    # ncouche = size(couche,"r")
    
    # zbase = couche(:,2)
    # maille = couche(:,4)
    
#     ne = 0
	
#     for i=1:size(couche,"r")
#         // Longueur d'un élément
#         if i==1 then
#             L=(nsup_pieux - zbase(i))/maille(i)
#         else
#             L=(zbase(i-1)-zbase(i))/maille(i)
#         end
        
# 		// frottement latéral
# 		qs = couche(i,3)
		
#         for j=1:maille(i)
			
# 			ne = ne+1
# 			ninf_element = nsup_element - L
			
# 			// Longeur élément Niveau sup Numéro du couche Numéro effort 
# 			element(ne,:) = [L nsup_element i 0 0 0 qs 0] // [L nsup_element i neffort qi1 qi qs ks]
# 			nsup_element = ninf_element
#         end // maille
#     end
# endfunction
# // =====================
# // MAILLAGE VERTICAL DES PIEUX SUIVANT LES PRESSIONS EXTERIEURES
# function element = pression_ext(element, pression)
# 	ne = size(element,"r")
# 	for i=1:ne
		
# 		nsup_element = element(i,2)
# 		ninf_element = nsup_element - element(i,1)
		
# 		qi1 = 0
# 		qi = 0
		
# 		for k=1:size(pression,"r")
# 			nsup_pression=pression(k,1)
# 			ninf_pression=pression(k,2)
			
# 			q0=pression(k,3)
# 			q1=pression(k,4)
			
# 			nmax=min(nsup_element,nsup_pression)
# 			nmin=max(ninf_element,ninf_pression)
			
# 			if nmin < nmax then
# 				if nsup_pression > nmax then
# 					qi1 = qi1 + q0+(q1-q0)*(nsup_pression-nmax)/(nsup_pression-ninf_pression)
# 				else
# 					qi1 = qi1 + q0
# 				end
# 				if ninf_pression < nmin then
# 					qi = qi + q0+(q1-q0)*(nsup_pression-nmin)/(nsup_pression-ninf_pression)
# 				else
# 					qi = qi + q1
# 				end
# 			end
# 		end
# 		element(i,5) = qi1
# 		element(i,6) = qi
# 	end
# endfunction
# // =====================
# // MAILLAGE VERTICAL DES PIEUX SUIVANT LES EFFORTS EXTERIEURS
# function element = effort_ext(element, efforts)
# 	// Effort en haut de l'élément
# 	ne = size(element,"r")
# 	for i=1:ne
		
# 		nsup_element = element(i,2)
# 		ninf_element = nsup_element - element(i,1)
		
# 		for k=1:size(efforts,"r")
# 			if (efforts(k,1) > ninf_element) & (efforts(k,1) <= nsup_element) then
# 				if (efforts(k,1) - ninf_element) > (nsup_element - efforts(k,1)) then
# 					element(i,4) = k
# 					nsup_element = efforts(k,1)
# 					element(i,2) = nsup_element
# 					// Premier élément
# 					if i > 1 then
# 						// Rectifier L élément supérieur
# 						element(i-1,1) = element(i-1,2) - nsup_element
# 					end
# 				else
# 					// Dernier élément => rajouter un élément
# 					if i == ne then
# 						element(ne + 1,:) = element(ne,:)
# 					end
					
# 					element(i + 1,1) = efforts(k,1) - element(i + 1,2) + element(i + 1,1)
# 					element(i + 1,2) = efforts(k,1)
# 					element(i + 1,4) = k
					
# 					ninf_element = efforts(k,1)
# 				end
# 				element(i,1) = nsup_element - ninf_element
#             end
# 		end
# 	end
# endfunction
# // =====================
# // RAIDEUR HORIZONTALE DU PIEU SUIVANT DEPLACEMENTS
# function element = raideur_element(element, couche, pieux, z)
# 	ne = size(element,"r")
# 	for i=1:ne
# 		element(i,8) = raideur_reelle(pieux(1), z(i), couche(element(i,3),5), couche(element(i,3),6), couche(element(i,3),7), couche(element(i,3),8))
# 	end
# endfunction
# // =====================
# // RAIDEUR AVEC 2 PALIERS
# function k = raideur_reelle(dia, z, ks1, pmax1, ks2, pmax2)
# 	// 2 paliers
# 	k = ks1
# 	if z>0 then
# 		if z>(pmax1*dia/ks1+(pmax2-pmax1)*dia/ks2) then
# 			k = pmax2*dia/z
# 		else z>pmax1*dia/ks1
# 			k = ks2
# 		end
# 	end
# endfunction
# // ==============================================================================================
# // ==============================================================================================
# // MAILLAGE SECTION BETON
# function [Xb,Yb,Sb,Xa,Ya,Sa] = maille_sect(sect,aciers,dimen,n)
# 	// dimen: 2: 2D et 3: 3D
# 	if dimen == 3 then
# 		// SECTION BETON
# 	    if sect(1)==1 then
#     	    // Section circulaire
#         	Dext = sect(2)
#         	Dint = sect(3)
# 			// Rayons
# 			Rext = Dext/2; //m
# 			Rint = Dint/2; //m
# 			[Xb,Yb,Sb]=betonc_3D(Rext,Rint,n);
# 			// ACIERS
# 			[Xa,Ya,Sa]=acierc_3D(aciers);
# 		elseif sect(1)==2 then
# 			// Section rectangulaire
# 			// BETON
# 			[Xb,Yb,Sb]=betonr_3D(sect(2),sect(3),n);
# 			// ACIERS
# 			[Xa,Ya,Sa]=acierr_3D(aciers);
# 		end
# 	elseif dimen == 2 then
# 		// SECTION BETON
# 		if sect(1)==1 then
# 			// Section circulaire
# 			Dext = sect(2)
# 			Dint = sect(3)
# 			// Rayons
# 			Rext = Dext/2; //m
# 			Rint = Dint/2; //m
# 			[Yb,Sb]=betonc(Rext,Rint,n);
# 			// ACIERS
# 			[Ya,Sa]=acierc(aciers);
# 			Xb = zeros(size(Yb,"r"),size(Yb,"c"))
# 			Xa = zeros(size(Ya,"r"),size(Ya,"c"))
# 		elseif sect(1)==2 then
# 			// Section rectangulaire
# 			b = sect(2);		//(m)
# 			h = sect(3);		//(m)
# 			// MAILLAGE SECTION BETON RECTANGLE
# 			Sb =  b*ones(n,1)*h/n;
# 			for i=1:n
# 				Yb(i) = (i-0.5)*h/n-h/2;
# 			end
		
# 			Ya = aciers(:,4)
# 			Sa = zeros(size(aciers,"r"),1)
# 			for i = 1:size(aciers,"r")
# 				Sa(i) = aciers(i,1)*%pi*aciers(i,2)^2/4/1000000; //m2, aire d'un bars
# 			end
# 			Xb = zeros(size(Yb,"r"),size(Yb,"c"))
# 			Xa = zeros(size(Ya,"r"),size(Ya,"c"))
# 		end
	
# 	end
	
# endfunction
# // MAILLAGE SECTION BETON CIRCULAIRE (3D)
# function [Xb,Yb,Sb]=betonc_3D(Rext,Rint,n)
# 	// Surface of an element
# 	s = %pi*(Rext^2-Rint^2)/n; //m2
# 	// Side longer
# 	d = sqrt(s); // m
# 	// Maillage
# 		// Number of circles
# 	nc = round((Rext-Rint)/d);
# 	d = (Rext-Rint)/nc;
# 	k = 0;
# 	for i=1:nc
# 		// Number of sildes
# 		Rexti = Rext-(i-1)*d;
# 		Rinti = Rext-i*d;
# 		Rmoy = (Rexti+Rinti)/2;
# 		ns = round(2*%pi*Rmoy/d);
# 		si = %pi*(Rexti^2-Rinti^2)/ns; //m2
# 		phi = %pi/ns;
# 		Rcdg = (Rexti+Rinti-Rexti*Rinti/(Rexti+Rinti))*(2*sin(phi)/3/phi/cos(phi/2));
# 		// Section of a slide
# 		for j=1:ns
# 			k = k+1;
# 			Xb(k) = Rcdg*cos((j-0.5)/ns*2*%pi);
# 			Yb(k) = Rcdg*sin((j-0.5)/ns*2*%pi);
# 			Sb(k) = si;
# 		end
# 	end
# endfunction
# // =====================
# // MAILLAGE SECTION BETON CIRCULAIRE (2D)
# function [Yb,Sb]=betonc(Rext,Rint,n)
# 	// Surface of an element
# 	s = %pi*(Rext^2-Rint^2)/n; //m2
# 	// Side longer
# 	d = sqrt(s); // m
# 	// Maillage
# 		// Number of circles
# 	nc = round((Rext-Rint)/d);
# 	d = (Rext-Rint)/nc;
# 	k = 0;
# 	for i=1:nc
# 		// Number of sildes
# 		Rexti = Rext-(i-1)*d;
# 		Rinti = Rext-i*d;
# 		Rmoy = (Rexti+Rinti)/2;
# 		ns = round(2*%pi*Rmoy/d);
# 		si = %pi*(Rexti^2-Rinti^2)/ns; //m2
# 		phi = %pi/ns;
# 		Rcdg = (Rexti+Rinti-Rexti*Rinti/(Rexti+Rinti))*(2*sin(phi)/3/phi/cos(phi/2));
# 		// Section of a slide
# 		for j=1:ns
# 			k = k+1;
# 			Yb(k) = Rcdg*sin((j-0.5)/ns*2*%pi);
# 			Sb(k) = si;
# 		end
# 	end
# endfunction
# // =====================
# // MAILLAGE SECTION BETON RECTANGLE
# function [Xb,Yb,Sb]=betonr_3D(b,h,n)
# 	// Surface of an element
# 	s = b*h/n; //m2
# 	// Side longer
# 	d = sqrt(s); // m
# 	// Maillage
# 	nb = round(b/d);
# 	nh = round(h/d);
#     si = b*h/(nb*nh); //m2
# 	for i=1:(nb*nh)
#         ih = floor((i-0.5)/nb)+1;
#         ib = modulo((i-0.5),nb)+0.5;
#         Xb(i) = (ib-0.5)*b/nb-b/2;
#         Yb(i) = (ih-0.5)*h/nh-h/2;
#         Sb(i) = si;
# 	end
# endfunction
# // ==============================================================================================
# // ==============================================================================================
# // MAILLAGE DES BARRES ACIER
# // SECTION CIRCULAIRE ACIER (3D)
# function [Xa,Ya,Sa]=acierc_3D(aciers)
# 	[nr,nc]=size(aciers);
# 	k = 0;
# 	for i=1:nr
# 		na = aciers(i,1);	// number of bars on the circle
# 		A = %pi*aciers(i,2)^2/4/1000000; //m2, aire d'un bars
# 		Ra = aciers(i,3);
# 		for j=1:na
# 			k = k+1;
# 			Xa(k) = Ra*cos((j-0.5)/na*2*%pi);
# 			Ya(k) = Ra*sin((j-0.5)/na*2*%pi);
# 			Sa(k) = A;
# 		end
# 	end
# endfunction
# // SECTION CIRCULAIRE ACIER (2D)
# function [Ya,Sa]=acierc(aciers)
# 	[nr,nc]=size(aciers);
# 	k = 0;
# 	for i=1:nr
# 		na = aciers(i,1);	// number of bars on the circle
# 		A = %pi*aciers(i,2)^2/4/1000000; //m2, aire d'un bars
# 		Ra = aciers(i,3);
# 		for j=1:na
# 			k = k+1;
# 			Ya(k) = Ra*sin((j-0.5)/na*2*%pi);
# 			Sa(k) = A;
# 		end
# 	end
# endfunction
# // SECTION RECTANGULAIRE ACIER (3D)
# function [Xa,Ya,Sa]=acierr_3D(aciers)
# 	[nr,nc]=size(aciers);
# 	k = 0;
# 	for i=1:nr
# 		na = aciers(i,1);	// number of bars on the circle
# 		A = %pi*aciers(i,2)^2/4/1000000; //m2, aire d'un bars
# 		x1 = aciers(i,3);
# 		y1 = aciers(i,4);
# 		x2 = aciers(i,5);
# 		y2 = aciers(i,6);
# 		if na>1 then
# 			for j=1:na
# 				k = k+1;
# 				Xa(k) = x1+(j-1)*(x2-x1)/(na-1);
# 				Ya(k) = y1+(j-1)*(y2-y1)/(na-1);
# 				Sa(k) = A;
# 			end
# 		else
# 			k = k+1;
# 			Xa(k) = x1;
# 			Ya(k) = y1;
# 			Sa(k) = A;
# 		end
		
# 	end
# endfunction

