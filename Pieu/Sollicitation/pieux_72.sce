funcprot(0)
clear
clc

// ===============================================
// A faire :
// QP 15% en traction

// ==========================================================================================================================
// ATTENTION: 
// - MOMENT EN TRACTION NEGLIGE (ligne 78-> 81)
// - Sous combinaisons caractéristiques : sc <= 0.6*fck
// - Sous combinaisons QP : sc <= 0.45*fck
// ==========================================================================================================================

Ebb = 20000 // MPa
getd('C:\Users\mnnguyen\Desktop\Luclak\core')
getd('C:\Users\mnnguyen\Desktop\Luclak\pieux')

/*
for i = 1:length(X)
//for i = 1:1
	
	log_str = disp_log(log_str, "==========================================================================================")
	log_str = disp_log(log_str, "******************************************************************************************")
	log_str = disp_log(log_str, "Pieu " + NOM(i) + " de diamètre " + string(phi(i)) + "(m) en processus de vérification GEO/STR (béton et armatures)")
	log_str = disp_log(log_str, "******************************************************************************************")
	log_str = disp_log(log_str, "==========================================================================================")

	phi_ini = phi(i)
	phi_pas = 0
	
	iii = 1
	
	while phi_pas ~= phi(i) // Pas de calcul
	
	phi_pas = phi(i);
	
	dep_tete = 0		// Déplacement maximal
	
	[pieux, couchei, el, i_phi, n_bars, d_bars, e_bars, niv_arm_mini, aciers, i_dia, dt_bars, et_bars, i_diat, niv_armt_mini, besoin_arme, niv_compression] = pieux_ini(couche, raideur, h_element, arm_mini, bars, fck(i), PROFIL(i), phi(i), niv_sup(i), niv_eff(i), niv_inf(i), Ebb);
				
	// Armatures maximales finales
	n_bars3 = n_bars
	d_bars3 = d_bars
	
	dt_bars3 = dt_bars
	et_bars3 = et_bars
	
	dt_bars2 = ones(size(besoin_arme,1),1)*dt_bars
	et_bars2 = ones(size(besoin_arme,1),1)*et_bars
	
	
	// solli_pieu
	for j = 1:12 // Toute les combinaisons
//	for j = 1:1
	//for j = [1 2 5 6 7] 
		
		if isin(j,[1 5]) then
			Ebb = 10000	// MPa
		else
			Ebb = 20000	// MPa
		end
		
		[pieux, couchei, el, i_phi, n_bars, d_bars, e_bars, niv_arm_mini, aciers, i_dia, dt_bars, et_bars, i_diat, niv_armt_mini, besoin_arme, niv_compression] = pieux_ini(couche, raideur, h_element, arm_mini, bars, fck(i), PROFIL(i), phi(i), niv_sup(i), niv_eff(i), niv_inf(i), Ebb);
		
		log_str = disp_log(log_str, "==========================================================================================")
		log_str = disp_log(log_str, "******************************************************************************************")
		log_str = disp_log(log_str, NOM(i) + " Calcul des efforts en tête à la combinaison n°" + string(j))
		log_str = disp_log(log_str, "******************************************************************************************")
		log_str = disp_log(log_str, "==========================================================================================")
		// ================================================================================
		// LES EFFORTS EN TETE
		// ================================================================================
		
		if isin(j,[1 2]) then
			// ELS - EN COMPRESSION
			//			Niv(m) 		N(MN)		V(MN)		M(MNm) 
			efforts = [niv_sup(i) FV(i,j)/100 FH(i,j)/100 MM(i,j)/100]
		elseif isin(j,[5 6]) then
			// ELS - EN TRACTION
			//			Niv(m) 		N(MN)			V(MN)					M(MNm) 
			efforts = [niv_sup(i) FV(i,j)/100 FH(i,pmodulo(j,4))/100 MM(i,pmodulo(j,4))/100]
		elseif isin(j,[3 4]) then
			// ELU - EN COMPRESSION
			//			Niv(m) 		N(MN)		V(MN)		M(MNm) 
			efforts = [niv_sup(i) FV(i,j)/100 FH(i,j)/100 MM(i,j)/100]
		elseif isin(j,[7:1:12]) then
			// ELU - EN TRACTION
			//			Niv(m) 			N(MN)		V(MN)				M(MNm) 
			efforts = [niv_sup(i) FV(i,j)/100 FH(i,2+pmodulo(j,2))/100 MM(i,j)/100]
		end
		
		// MOMENT EN TRACTION NEGLIGE
		if efforts(2) < 0 then
			efforts(4) = 0
		end
		
		log_str = disp_log(log_str, "FV = " + string(efforts(2)) + "MN, FH = " + string(efforts(3)) + "MN, M = " + string(efforts(4)) + "MNm")
		log_str = disp_log(log_str, "Calcul des sollicitations à la combinaison n°" + string(j))
		
		// ================================================================================
		// LES SOLLICITATIONS
		// ================================================================================
		// Application des efforts en tête
		el = effort_ext(el, efforts)
		
		[M_p, V_p, x_p, z_p, N_p, besoin_arme, niv_compression] = solli_pieu(couchei, pieux, el, h_element, efforts, besoin_arme, distance(i))
		
		[M_pmax, n_M_pmax] = max(M_p)
		[V_pmax, n_V_pmax] = max(V_p)
		
		// Réinitialement des valeurs
		fa_min= -1000
		fa_min2 = -1000
		fb_max = 1000
		fb_max2 = 1000
		s_lim_ELS_ed = 0
			
		if isin(j,[1 2 5 6]) then
			
			// Vérification de déplacement maximal en tête
			dep_tete = max(dep_tete,max(z_p(1),-z_p(1)))
			// ====================================================================================================
			// VERIFICATION LA CONTRAINTE DES ARMATURES LONGITUDINALES A ELS
			// ====================================================================================================
			log_str = disp_log(log_str, "==========================================================================================")
			log_str = disp_log(log_str, NOM(i) + " VERIFICATION LA CONTRAINTE DES ARMATURES LONGITUDINALES A ELS, Combinaison n°" + string(j))
			
			n_temp = 1
			i_dia = pos(d_bars3, bars)
			aciers = [n_bars3 d_bars3 e_bars]
			
			// QUASI-PERMANENTE
			if isin(j,[1 5]) then
				sc_cara = 0.45*fck(i)
			// CARACTERISTIQUE
			else
				sc_cara = 0.60*fck(i)
			end
			
			log_str = disp_log(log_str, "Contrainte limite béton : " + string(sc_cara) + "MPa")
			while (((-min(fa_min, fa_min2)) > s_lim_ELS_ed) | (max(fb_max,fb_max2) > sc_cara)) & (n_temp < 100)
				n_temp = n_temp + 1
				// Cas 1 - Moment maximal + Effort normal au niveau
				log_str = disp_log(log_str, "Cas 1 - Moment maximal + Effort normal au niveau")
				[ea_min, eb_max, eb_min, fb_max, fa_min, temp, nb, Yb_cdg, Ya_cdg, Sb_tot, Sa_tot, fa_tot] = section_2D([1 arm_mini(i_phi,1) 0] , 100, 50, aciers, [N_p(n_M_pmax,2) M_pmax], dia_beton, Ea_p, EaEb, fyd, fcd, palier_acier, "ELS" )
				log_str(size(log_str,1) + 1,:) = "aciers, N_p(n_M_pmax,2), M_pmax, ea_min, eb_max, eb_min, fb_max, fa_min, sum(temp), nb"
				log_str = log_matrix(%f, log_str, [aciers, N_p(n_M_pmax,2), M_pmax, ea_min, eb_max, eb_min, fb_max, fa_min, sum(temp), nb])
		
				// Cas 2 - Moment maximal + Effort normal en tête
				log_str = disp_log(log_str, "Cas 2 - Moment maximal + Effort normal en tête")
				[ea_min2, eb_max2, eb_min2, fb_max2, fa_min2, temp, nb, Yb_cdg, Ya_cdg, Sb_tot, Sa_tot, fa_tot] = section_2D([1 arm_mini(i_phi,1) 0] , 100, 50, aciers, [efforts(2) M_pmax], dia_beton, Ea_p, EaEb, fyd, fcd, palier_acier, "ELS" )
				log_str(size(log_str,1) + 1,:) = "aciers, efforts(2), M_pmax, ea_min2, eb_max2, eb_min2, fb_max2, fa_min2, sum(temp), nb"
				log_str = log_matrix(%f, log_str, [aciers, efforts(2), M_pmax, ea_min2, eb_max2, eb_min2, fb_max2, fa_min2, sum(temp), nb])
				
				// Vérifier la section est entière tendue à QP?
				// Si, oui s_lim = 600.w, non s_lim = 1000.w
				if isin(j,[1 5]) & min(eb_max, eb_max2) < 0 then
					s_lim_ELS_ed = 600*fiss_QP
					log_str(size(log_str,1) + 1,:) = "Section entièrement tendue:"
					log_str(size(log_str,1) + 1,:) = " eb_max = " + string(max(eb_max, eb_max2)) + " et eb_min = " + string(min(eb_min,eb_min2)) + " fb_max = " + string(max(fb_max,fb_max2)) + " et fa_min = " + string(min(fa_min, fa_min2))
				else
					s_lim_ELS_ed = 1000*fiss_QP
					log_str(size(log_str,1) + 1,:) = "Section partiellement comprimée:"
					log_str(size(log_str,1) + 1,:) = " eb_max = " + string(max(eb_max, eb_max2)) + " et eb_min = " + string(min(eb_min,eb_min2)) + " fb_max = " + string(max(fb_max,fb_max2)) + " et fa_min = " + string(min(fa_min, fa_min2))
				end
		
				s_lim_ELS_ed = min(s_lim_ELS, s_lim_ELS_ed)

				log_str = disp_log(log_str, "Contrainte limite acier : s_lim_ELS_ed = " + string(s_lim_ELS_ed) + "MPa")
				
				if (((-min(fa_min, fa_min2)) > s_lim_ELS_ed) | (max(fb_max,fb_max2) > sc_cara))
					// Limiter l'espacement entre les barres
					if (2*%pi*e_bars/nbars_c(aciers(1)+2)) > (esp_limite + 1.1*d_bars3/1000) then
						// Augmenter le nombre des bars
						aciers(1) = nbars_c(aciers(1)+2)
					elseif (i_dia+1) <= length(bars) then
						// Augmenter le diamètre
						i_dia = i_dia + 1
						aciers(2) = bars(i_dia)
					else
						log_str = disp_log(log_str, "Section est trop petite, la distance entre les barres est de " + string(2*%pi*e_bars/aciers(1)) + "m")
						i_phi = i_phi + 1
						log_str = disp_log(log_str, "!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
						log_str = disp_log(log_str, "Nouveau diamètre de pieu: " + string(arm_mini(i_phi,1)))
						
						L_temp = niv_sup(i)-niv_inf(i)
						fck(i) = fck(i)*calcul_k2(phi(i), L_temp)/calcul_k2(arm_mini(i_phi,1), L_temp)
						phi(i) = arm_mini(i_phi,1)
						[fcd, fyd, vmin_p, fcdpl, fctdpl, sclim, Crdc] = contrainte_mat(fck(i))
						
						[pieux, couchei, el, i_phi, n_bars, d_bars, e_bars, niv_arm_mini, aciers, i_dia, dt_bars, et_bars, i_diat, niv_armt_mini, besoin_arme, niv_compression] = pieux_ini(couche, raideur, h_element, arm_mini, bars, fck(i), PROFIL(i), phi(i), niv_sup(i), niv_eff(i), niv_inf(i), Ebb)
						
						// Recalculer les efforts
						el = effort_ext(el, efforts)
						[M_p, V_p, x_p, z_p, N_p, besoin_arme, niv_compression] = solli_pieu(couchei, pieux, el, h_element, efforts, besoin_arme, distance(i))
						[M_pmax, n_M_pmax] = max(M_p)
						[V_pmax, n_V_pmax] = max(V_p)
		
					end // if: espacement suffisant pour augmenter le nombre de barres
				end // if: fa ou fb trop important
				
			end
			
			
			// Calcul de déplacement (ELS uniquement)
			dep_tete = max(dep_tete,max(z_p(1),-z_p(1)))
			
			log_str = disp_log(log_str, "Armatures maximales de la combinaison:      " + string(aciers(1)) + "HA" + string(aciers(2)) + "   (Nombre de boucles de calcul :" + string(n_temp) + ")")
			if (n_bars3*d_bars3*d_bars3) < (aciers(1)*aciers(2)^2) then
				n_bars3 = aciers(1)
				d_bars3 = aciers(2)
			end
			
			// =====================================================================================
			// Vérifier quel niveau les armatures minimales sont valables
			log_str = disp_log(log_str, "============================================================================================")
			// Armatures minimales
			log_str = disp_log(log_str, NOM(i) + " Vérifier le niveau possible des armatures minimales (ELS):")
			aciers = [n_bars d_bars e_bars]
			log_str = disp_log(log_str, string_vector(aciers))
			// Réinitialement des valeurs
			fa_min= -1000
			fb_max = 1000
			s_lim_ELS_ed = 0
			ii = n_M_pmax
			while (((-fa_min) > s_lim_ELS_ed) | (fb_max > sc_cara)) & (ii<length(M_p)) 
				ii = ii + 1
				[ea_min, eb_max, eb_min, fb_max, fa_min, temp, nb, Yb_cdg, Ya_cdg, Sb_tot, Sa_tot, fa_tot] = section_2D([1 arm_mini(i_phi,1) 0] , 100, 50, aciers, [N_p(ii,2) M_p(ii)], dia_beton, Ea_p, EaEb, fyd, fcd, palier_acier, "ELS" )
				log_str(size(log_str,1) + 1,:) = "N_p(ii,1), aciers, N_p(ii,2), M_p(ii), M_pmax, ea_min, eb_max, eb_min, fb_max, fa_min, sum(temp), nb"
				log_str = log_matrix(%f, log_str, [N_p(ii,1), aciers, N_p(ii,2), M_p(ii), M_pmax, ea_min, eb_max, eb_min, fb_max, fa_min, sum(temp), nb])
				// Vérifier la section est entière tendue à QP?
				// Si, oui s_lim = 600.w, non s_lim = 1000.w
				if isin(j,[1 5]) & min(eb_max, eb_max2) < 0 then
					s_lim_ELS_ed = 600*fiss_QP
					log_str(size(log_str,1) + 1,:) = "Section entièrement tendue:"
					log_str(size(log_str,1) + 1,:) = " eb_max = " + string(max(eb_max, eb_max2)) + " et eb_min = " + string(min(eb_min,eb_min2)) + " fb_max = " + string(max(fb_max,fb_max2)) + " et fa_min = " + string(min(fa_min, fa_min2))
				else
					s_lim_ELS_ed = 1000*fiss_QP
					log_str(size(log_str,1) + 1,:) = "Section partiellement comprimée:"
					log_str(size(log_str,1) + 1,:) = " eb_max = " + string(max(eb_max, eb_max2)) + " et eb_min = " + string(min(eb_min,eb_min2)) + " fb_max = " + string(max(fb_max,fb_max2)) + " et fa_min = " + string(min(fa_min, fa_min2))
				end
			end
			
			if niv_arm_mini < ii then
				niv_arm_mini = ii
			end
			
			log_str = disp_log(log_str, "Niveau où les armatures minimales sont valables: " + string(N_p(ii,1)) + " avec les efforts " + "FV = " + string(N_p(ii,2)) + "MN, M = " + string(M_p(ii)) + "MNm")
			// End: vérification à l'ELS
				
		elseif isin(j,[3 4 7:1:12]) then
			
			// ====================================================================================================
			// VERIFICATION DES ARMATURES LONGITUDINALES A ELU :
			// ====================================================================================================
			// - CONTRAINTE ARMATURES < fyd = fy / 1.15
			// - DEFORMATION DU BETON
			log_str = disp_log(log_str, "==========================================================================================")
			log_str = disp_log(log_str, NOM(i) + " VERIFICATION DES ARMATURES LONGITUDINALES A ELU ")
			log_str = disp_log(log_str, "FV = " + string(efforts(2)) + "MN, FH = " + string(efforts(3)) + "MN, M = " + string(efforts(4)) + "MNm")
			
			[fcd, fyd, vmin_p, fcdpl, fctdpl, sclim, Crdc] = contrainte_mat(fck(i))
			
			n_temp = 1
			eb_max = 10
			eb_max2 = 10
			
			// Section soumise à une charge approximativement centrée ? §6.1 (5) EN 1992-1-1
			//if (M_pmax/N_p(max(min(n_M_pmax,length(N_p)),1),2) < 0.1*arm_mini(i_phi,1)) & N_p(n_M_pmax,2) > 0 then
//			disp("====================")
//			disp("n_M_pmax = " + string(n_M_pmax) + " size(N_p) " + string(size(N_p)))
			if (M_pmax/N_p(n_M_pmax,2) < 0.1*arm_mini(i_phi,1)) & N_p(n_M_pmax,2) > 0 then
				esp_cu = 2.0
			else
				esp_cu = 3.5
			end
			if (M_pmax/efforts(2) < 0.1*arm_mini(i_phi,1)) & efforts(2) > 0 then
				esp_cu2 = 2.0
			else
				esp_cu2 = 3.5
			end
			log_str = disp_log(log_str, "Limite de déformation du béton :" + string_vector([esp_cu esp_cu2]) + "%o")
			
			i_dia = pos(d_bars3, bars)
			aciers = [n_bars3 d_bars3 e_bars]
			
			// Vérification de la section critique
			while (eb_max > esp_cu | eb_max2 > esp_cu2 | -eb_max > (fyd/200) | -eb_max2 > (fyd/200) | max(s_cp, s_cp2) > fcdpl) & (n_temp < 100)
				n_temp = n_temp + 1
				// Cas 1 - Moment maximal + Effort normal au niveau
				log_str = disp_log(log_str, "Cas 1 - Moment maximal + Effort normal au niveau")
				[ea_min, eb_max, eb_min, fb_max, fa_min, temp, nb, Yb_cdg, Ya_cdg, Sb_tot, Sa_tot, fa_tot] = section_2D([1 arm_mini(i_phi,1) 0] , 100, 50, aciers, [N_p(n_M_pmax,2) M_pmax], dia_beton, Ea_p, EaEb, fyd, fcd, palier_acier, "ELU" )
				log_str(size(log_str,1) + 1,:) = "aciers, N_p(n_M_pmax,2), M_pmax, ea_min, eb_max, eb_min, fb_max, fa_min, sum(temp), nb"
				log_str = log_matrix(%f, log_str, [aciers, N_p(n_M_pmax,2), M_pmax, ea_min, eb_max, eb_min, fb_max, fa_min, sum(temp), nb])
				s_cp = N_p(n_M_pmax,2)/Sb_tot	// §12.2.1 (8) NF P 94-262
				
				// Cas 2 - Moment maximal + Effort normal en tête
				log_str = disp_log(log_str, "Cas 2 - Moment maximal + Effort normal en tête")
				[ea_min2, eb_max2, eb_min2, fb_max2, fa_min2, temp, nb2, Yb_cdg2, Ya_cdg2, Sb_tot2, fa_tot2] = section_2D([1 arm_mini(i_phi,1) 0] , 100, 50, aciers, [efforts(2) M_pmax], dia_beton, Ea_p, EaEb, fyd, fcd, palier_acier, "ELU" )
				s_cp2 = efforts(2)/Sb_tot2	// §12.2.1 (8) NF P 94-262
				log_str(size(log_str,1) + 1,:) = "aciers, efforts(2), M_pmax, ea_min2, eb_max2, eb_min2, fb_max2, fa_min2, sum(temp), nb"
				log_str = log_matrix(%f, log_str, [aciers, efforts(2), M_pmax, ea_min2, eb_max2, eb_min2, fb_max2, fa_min2, sum(temp), nb])
				
				if (eb_max > esp_cu | eb_max2 > esp_cu2 | -eb_max > (fyd/200) | -eb_max2 > (fyd/200) | max(s_cp, s_cp2) > fcdpl)
					// Limiter l'espacement entre les barres
					if (2*%pi*e_bars/nbars_c(aciers(1)+2)) > (esp_limite + 1.1*d_bars3/1000) then
						// Augmenter le nombre des bars
						aciers(1) = nbars_c(aciers(1)+2)
					elseif (i_dia+1) <= length(bars) then
						// Augmenter le diamètre
						i_dia = i_dia + 1
						aciers(2) = bars(i_dia)
					else
						log_str = disp_log(log_str, "Section est trop petite, la distance entre les barres est de " + string(2*%pi*e_bars/aciers(1)) + "m")
						i_phi = i_phi + 1
						log_str = disp_log(log_str, "!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
						log_str = disp_log(log_str, "Nouveau diamètre de pieu: " + string(arm_mini(i_phi,1)))
						
						L_temp = niv_sup(i)-niv_inf(i)
						fck(i) = fck(i)*calcul_k2(phi(i), L_temp)/calcul_k2(arm_mini(i_phi,1), L_temp)
						phi(i) = arm_mini(i_phi,1)
						[fcd, fyd, vmin_p, fcdpl, fctdpl, sclim, Crdc] = contrainte_mat(fck(i))
						
						[pieux, couchei, el, i_phi, n_bars, d_bars, e_bars, niv_arm_mini, aciers, i_dia, dt_bars, et_bars, i_diat, niv_armt_mini, besoin_arme, niv_compression] = pieux_ini(couche, raideur, h_element, arm_mini, bars, fck(i), PROFIL(i), phi(i), niv_sup(i), niv_eff(i), niv_inf(i), Ebb)
						
						// Recalculer les efforts
						el = effort_ext(el, efforts)
						[M_p, V_p, x_p, z_p, N_p, besoin_arme, niv_compression] = solli_pieu(couchei, pieux, el, h_element, efforts, besoin_arme, distance(i))
						[M_pmax, n_M_pmax] = max(M_p)
						[V_pmax, n_V_pmax] = max(V_p)
						
					end // if: espacement suffisant pour augmenter le nombre de barres
				end // if: eb trop important
				
			end // While: Vérification de la section critique
			
			log_str = disp_log(log_str, "Armatures maximales de la combinaison:      " + string(aciers(1)) + "HA" + string(aciers(2)) + "   (Nombre de boucles de calcul :" + string(n_temp) + ")")
			if (n_bars3*d_bars3*d_bars3) < (aciers(1)*aciers(2)^2) then
				n_bars3 = aciers(1)
				d_bars3 = aciers(2)
			end
			
			// =====================================================================================
			// Vérifier quel niveau les armatures minimales sont valables
			log_str = disp_log(log_str, "============================================================================================")
			// Armatures minimales
			log_str = disp_log(log_str, NOM(i) + " Vérifier le niveau possible des armatures minimales (ELU):")
			aciers = [n_bars d_bars e_bars]
			log_str = disp_log(log_str, string_vector(aciers))
			// Réinitialement des valeurs
			eb_max = 10
			eb_max2 = 10

			ii = n_M_pmax
			while (eb_max > esp_cu | (-eb_max) > (fyd/200) | -ea_min > 5) & (ii<length(M_p))
				// Section soumise à une charge approximativement centrée ? §6.1 (5) EN 1992-1-1
				if (M_p(ii)/N_p(ii,2) < 0.1*arm_mini(i_phi,1)) & N_p(ii,2) > 0 then
					esp_cu = 2.0
				else
					esp_cu = 3.5
				end
				
				ii = ii + 1
				if (abs(N_p(ii,2))/(%pi*arm_mini(i_phi,1)^2/4)+abs(M_p(ii))/(%pi*arm_mini(i_phi,1)^3/32)) > 0.1 then
					[ea_min, eb_max, eb_min, fb_max, fa_min, temp, nb, Yb_cdg, Ya_cdg, Sb_tot, Sa_tot, fa_tot] = section_2D([1 arm_mini(i_phi,1) 0] , 100, 50, aciers, [N_p(ii,2) M_p(ii)], dia_beton, Ea_p, EaEb, fyd, fcd, palier_acier, "ELU" )
					log_str(size(log_str,1) + 1,:) = "N_p(ii,1), aciers, N_p(ii,2), M_p(ii), ea_min, eb_max, eb_min, fb_max, fa_min, sum(temp), nb"
					log_str = log_matrix(%f, log_str, [N_p(ii,1), aciers, N_p(ii,2), M_p(ii), ea_min, eb_max, eb_min, fb_max, fa_min, sum(temp), nb])
				else
					ea_min =0; eb_max=0; eb_min=0; fb_max=0; fa_min=0; temp=0; nb=0; Yb_cdg=0; Ya_cdg; Sb_tot=0; Sa_tot=0
				end
			end // while : Vérifier quel niveau les armatures minimales sont valables
			
			if niv_arm_mini < ii then
				niv_arm_mini = ii
			end
			
			log_str = disp_log(log_str, "Niveau où les armatures minimales sont valables: " + string(N_p(ii,1)) + " avec les efforts " + "FV = " + string(N_p(ii,2)) + "MN, M = " + string(M_p(ii)) + "MNm")
				
		end // if : vérification armatures longitudinales ELS et ELU (else)
		
		if isin(j,[3 4 7:1:12]) then
			
			// ====================================================================================================
			// VERIFICATION DES ARMATURES TRANSVERSALES A ELU :
			// ====================================================================================================
			// 6,7,8 - le cisaillement est vérifié conformément à l'article 12.6.3 de la norme NF EN 1992-1-1 :
			// 6 - tcp < f cvd ?
			// 7 - A l'ELU, N Ed /A c ne peut dépasser fcd;pl
			// 8 - lorsque à l'ELU NEd /A c > 0,3f ck *, il convient de vérifier : tcp < f cvd /10
			log_str = disp_log(log_str, NOM(i) + " VERIFICATION DES ARMATURES TRANSVERSALES A ELU ")
			log_str = disp_log(log_str, "FV = " + string(efforts(2)) + "MN, FH = " + string(efforts(3)) + "MN, M = " + string(efforts(4)) + "MNm")
			[fcd, fyd, vmin_p, fcdpl, fctdpl, sclim, Crdc] = contrainte_mat(fck(i))
			
			for ii = 1:length(V_p)
				
				dt_bars = arm_mini(i_phi,14)
				et_bars = arm_mini(i_phi,16)
				i_diat = pos(dt_bars, bars)
				
				// Calculer la section à l'ELU
				if ii > niv_arm_mini then
					aciers = [n_bars d_bars e_bars]
				else
					aciers = [n_bars3 d_bars3 e_bars]
				end
				
				[ea_min, eb_max, eb_min, fb_max, fa_min, temp, nb, Yb_cdg, Ya_cdg, Sb_tot, Sa_tot, fa_tot] = section_2D([1 arm_mini(i_phi,1) 0] , 100, 50, aciers, [N_p(ii,2) M_p(ii)], dia_beton, Ea_p, EaEb, fyd, fcd, palier_acier, "ELU" )
				
				// Quand il y a de la compression dans le béton
				if eb_max > 0.01 then
					bw_p = 2*sqrt(arm_mini(i_phi,1)^2/4 - Ya_cdg*Ya_cdg)
					z_p = abs(Yb_cdg - Ya_cdg)
					d_p = abs(arm_mini(i_phi,1)/2 - Ya_cdg)
					s_cp = min(N_p(ii,2)/(%pi*arm_mini(i_phi,1)^2/4),0.2*fcd)
					
					VRdc = max((Crdc*(1+sqrt(200/d_p/1000))*(100*Sa_tot/bw_p/d_p*fck(i))^(1/3)+0.15*s_cp), (vmin_p+0.15*s_cp))*bw_p*d_p	// MN
					VRds = 2*%pi*dt_bars^2/4/et_bars/1000*z_p*fyd
					VRdmax = 1.0*bw_p*z_p*0.6*fcd	//MN
					
					log_str(size(log_str,1) + 1,:) = "Section partiellement (ou totalement) comprimée" + "N_p(ii,1) aciers N_p(ii,2) M_p(ii) V_p(ii) ea_min, eb_max, eb_min, fb_max, fa_min, sum(temp), nb, Yb_cdg, Ya_cdg, Sb_tot, Sa_tot bw_p z_p d_p VRdc VRds VRdmax"
					log_str = log_matrix(%f,log_str,[N_p(ii,1) aciers dt_bars et_bars N_p(ii,2) M_p(ii) V_p(ii) ea_min, eb_max, eb_min, fb_max, fa_min, sum(temp), nb, Yb_cdg, Ya_cdg, Sb_tot, Sa_tot bw_p z_p d_p VRdc VRds VRdmax])
					
					if abs(V_p(ii)) > max(VRdc, 0.01) then
						besoin_arme(ii,3) = %t
						
						// Vérifier s'il faut augmenter le diamètre
						while abs(V_p(ii)) > max(VRdmax, 0.01)
							log_str = disp_log(log_str, "Section est trop petite pour effort tranchant, Vrdmax = " + string(VRdmax) + "MN et Ved = " + string(V_p(ii)) + "MN au niveau : " + string(x_p(ii)))
							i_phi = i_phi + 1
							log_str = disp_log(log_str, "!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
							log_str = disp_log(log_str, "Nouveau diamètre de pieu: " + string(arm_mini(i_phi,1)))
							
							L_temp = niv_sup(i)-niv_inf(i)
							fck(i) = fck(i)*calcul_k2(phi(i), L_temp)/calcul_k2(arm_mini(i_phi,1), L_temp)
							phi(i) = arm_mini(i_phi,1)
							[fcd, fyd, vmin_p, fcdpl, fctdpl, sclim, Crdc] = contrainte_mat(fck(i))
							
							[pieux, couchei, el, i_phi, n_bars, d_bars, e_bars, niv_arm_mini, aciers, i_dia, dt_bars, et_bars, i_diat, niv_armt_mini, besoin_arme, niv_compression] = pieux_ini(couche, raideur, h_element, arm_mini, bars, fck(i), PROFIL(i), phi(i), niv_sup(i), niv_eff(i), niv_inf(i), Ebb)
							
							// Recalculer les efforts
							el = effort_ext(el, efforts)
							[M_p, V_p, x_p, z_p, N_p, besoin_arme, niv_compression] = solli_pieu(couchei, pieux, el, h_element, efforts, besoin_arme, distance(i))
							[M_pmax, n_M_pmax] = max(M_p)
							[V_pmax, n_V_pmax] = max(V_p)
							
							[ea_min, eb_max, eb_min, fb_max, fa_min, temp, nb, Yb_cdg, Ya_cdg, Sb_tot, Sa_tot, fa_tot] = section_2D([1 arm_mini(i_phi,1) 0] , 100, 50, aciers, [N_p(ii,2) M_p(ii)], dia_beton, Ea_p, EaEb, fyd, fcd, palier_acier, "ELU" )
							
							bw_p = 2*sqrt(arm_mini(i_phi,1)^2/4 - Ya_cdg*Ya_cdg)
							z_p = abs(Yb_cdg - Ya_cdg)
							VRdmax = 1.0*bw_p*z_p*0.6*fcd	//MN
						
							log_str = log_matrix(%f,log_str,[N_p(ii,1) aciers dt_bars et_bars N_p(ii,2) M_p(ii) V_p(ii) ea_min, eb_max, eb_min, fb_max, fa_min, sum(temp), nb, Yb_cdg, Ya_cdg, Sb_tot, Sa_tot bw_p z_p VRdmax])
						end // while: Ved > VRdmax
						
						
						// Asw_p = 2*%pi*dt_bars^2/4/et_bars/1000,  2 brins, unité m²/m
						// VRds = Asw_p*z_p*fyd			//MN
						while abs(V_p(ii)) > max(2*%pi*dt_bars^2/4/et_bars/1000*z_p*fyd, 0.01)
							log_str = disp_log(log_str, string(N_p(ii)) + " Il faut augmenter les armatures transversales : V_p(ii) = " + string(V_p(ii)) + " et VRds = " + string(2*%pi*dt_bars^2/4/et_bars/1000*z_p*fyd) + "  Armatures transversales précédentes : HA" + string(dt_bars) + " e = " + string(et_bars) + "mm")
							// Limiter l'espacement entre les barres
							if (et_bars-25)/1000 > (esp_limite + 1.1*dt_bars/1000) then
								// Augmenter le nombre des bars
								et_bars = et_bars - 25
							elseif (i_diat+1) <= length(bars) then
								// Augmenter le diamètre
								i_diat = i_diat + 1
								dt_bars = bars(i_diat)
							else
								log_str = disp_log(log_str, "Section est trop petite pour reprendre VEd, la distance entre les barres transversales est de " + string(et_bars) + "mm, Diamètre initial " + string(arm_mini(i_phi,1)))
								i_phi = i_phi + 1
								log_str = disp_log(log_str, "!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
								log_str = disp_log(log_str, "Nouveau diamètre de pieu: " + string(arm_mini(i_phi,1)))
								
								L_temp = niv_sup(i)-niv_inf(i)
								fck(i) = fck(i)*calcul_k2(phi(i), L_temp)/calcul_k2(arm_mini(i_phi,1), L_temp)
								phi(i) = arm_mini(i_phi,1)
								[fcd, fyd, vmin_p, fcdpl, fctdpl, sclim, Crdc] = contrainte_mat(fck(i))
								
								[pieux, couchei, el, i_phi, n_bars, d_bars, e_bars, niv_arm_mini, aciers, i_dia, dt_bars, et_bars, i_diat, niv_armt_mini, besoin_arme, niv_compression] = pieux_ini(couche, raideur, h_element, arm_mini, bars, fck(i), PROFIL(i), phi(i), niv_sup(i), niv_eff(i), niv_inf(i), Ebb)
								
								// Recalculer les efforts
								el = effort_ext(el, efforts)
								[M_p, V_p, x_p, z_p, N_p, besoin_arme, niv_compression] = solli_pieu(couchei, pieux, el, h_element, efforts, besoin_arme, distance(i))
								[M_pmax, n_M_pmax] = max(M_p)
								[V_pmax, n_V_pmax] = max(V_p)
								
								[ea_min, eb_max, eb_min, fb_max, fa_min, temp, nb, Yb_cdg, Ya_cdg, Sb_tot, Sa_tot, fa_tot] = section_2D([1 arm_mini(i_phi,1) 0] , 100, 50, aciers, [N_p(ii,2) M_p(ii)], dia_beton, Ea_p, EaEb, fyd, fcd, palier_acier, "ELU" )
								
								z_p = abs(Yb_cdg - Ya_cdg)
								
								log_str = log_matrix(%f,log_str,[N_p(ii,1) aciers dt_bars et_bars N_p(ii,2) M_p(ii) V_p(ii) ea_min, eb_max, eb_min, fb_max, fa_min, sum(temp), nb, Yb_cdg, Ya_cdg, Sb_tot, Sa_tot z_p])
								
								
							end // if: espacement suffisant pour diminuer espacement des barres
							log_str = disp_log(log_str, string(N_p(ii)) + " Nouvelles armatures transversales : V_p(ii)" + string(V_p(ii)) + " et VRds = " + string(2*%pi*dt_bars^2/4/et_bars/1000*z_p*fyd) + "Armatures transversales précédentes : HA" + string(dt_bars) + "e = " + string(et_bars) + "mm")
						end // while Ved > VRds
						
					end // if: VEd > VRdc
					
				else // eb_max < 0 : Quand la section est entièremet tendue: armatures longitudinales doivent reprendent effort tranchant
					
					log_str(size(log_str,1) + 1,:) = "Section entièremet tendue" + "N_p(ii,1) aciers N_p(ii,2) M_p(ii) V_p(ii) ea_min, eb_max, eb_min, fb_max, fa_min, sum(temp), nb, Yb_cdg, Ya_cdg, Sb_tot, Sa_tot fyd*n_bars3*%pi*d_bars3^2/4000000 fa_tot"
					log_str = log_matrix(%f,log_str,[N_p(ii,1) aciers N_p(ii,2) M_p(ii) V_p(ii) ea_min, eb_max, eb_min, fb_max, fa_min, sum(temp), nb, Yb_cdg, Ya_cdg, Sb_tot, Sa_tot fyd*n_bars3*%pi*d_bars3^2/4000000 fa_tot])
					
					while (fyd*n_bars3*%pi*d_bars3^2/4000000 + fa_tot) < abs(V_p(ii))
						// Limiter l'espacement entre les barres
						if (2*%pi*e_bars/nbars_c(aciers(1)+2)) > (esp_limite + 1.1*d_bars3/1000) then
							// Augmenter le nombre des bars
							aciers(1) = nbars_c(aciers(1)+2)
						elseif (i_dia+1) <= length(bars) then
							// Augmenter le diamètre
							i_dia = i_dia + 1
							aciers(2) = bars(i_dia)
						else
							log_str = disp_log(log_str, "Section est trop petite pour reprendre VEd, la distance entre les barres est de " + string(2*%pi*e_bars/aciers(1)) + "m, Diamètre initial " + string(arm_mini(i_phi,1)))
							i_phi = i_phi + 1
							log_str = disp_log(log_str, "!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!")
							log_str = disp_log(log_str, "Nouveau diamètre de pieu: " + string(arm_mini(i_phi,1)))
							
							L_temp = niv_sup(i)-niv_inf(i)
							fck(i) = fck(i)*calcul_k2(phi(i), L_temp)/calcul_k2(arm_mini(i_phi,1), L_temp)
							phi(i) = arm_mini(i_phi,1)
							[fcd, fyd, vmin_p, fcdpl, fctdpl, sclim, Crdc] = contrainte_mat(fck(i))
						
							[pieux, couchei, el, i_phi, n_bars, d_bars, e_bars, niv_arm_mini, aciers, i_dia, dt_bars, et_bars, i_diat, niv_armt_mini, besoin_arme, niv_compression] = pieux_ini(couche, raideur, h_element, arm_mini, bars, fck(i), PROFIL(i), phi(i), niv_sup(i), niv_eff(i), niv_inf(i), Ebb)
						
							// Recalculer les efforts
							el = effort_ext(el, efforts)
							[M_p, V_p, x_p, z_p, N_p, besoin_arme, niv_compression] = solli_pieu(couchei, pieux, el, h_element, efforts, besoin_arme, distance(i))
							[M_pmax, n_M_pmax] = max(M_p)
							[V_pmax, n_V_pmax] = max(V_p)
						
						end // if: espacement suffisant pour augmenter le nombre de barres
						[ea_min, eb_max, eb_min, fb_max, fa_min, temp, nb, Yb_cdg, Ya_cdg, Sb_tot, Sa_tot, fa_tot] = section_2D([1 arm_mini(i_phi,1) 0] , 100, 50, aciers, [N_p(ii,2) M_p(ii)], dia_beton, Ea_p, EaEb, fyd, fcd, palier_acier, "ELU" )
					end  // while: (fyd*Sa_tot - fa_tot) < Ved
					
				end // if ebmax > 0 
				
				
				if (dt_bars*dt_bars/et_bars) > (dt_bars2(ii)*dt_bars2(ii)/et_bars2(ii)) then
					dt_bars2(ii) = dt_bars
					et_bars2(ii) = et_bars
					
				end
				
				if (dt_bars*dt_bars/et_bars) > (dt_bars3*dt_bars3/et_bars3) then
					dt_bars3 = dt_bars
					et_bars3 = et_bars
				end
				
				// Section n'est pas entièrement comprimée
				if eb_min < -0.01 then
					besoin_arme(ii,1) = %t
				end
				
				// Vérifier la besoin armatures transversales
				if (eb_max > 0) & N_p(ii,2)>0 then				// Si la section est partiellement comprimée
					s_cp = N_p(ii,2)/Sb_tot	// §12.2.1 (8) NF P 94-262
					tcp_p = 1.5*abs(V_p(ii))/Sb_tot	// §12.6.3 (2) EN 1992-1-1
					if s_cp > sclim then
						fcvd = sqrt(fctdpl*fctdpl + s_cp*fctdpl - (s_cp/2 - sclim/2)^2)
					else
						fcvd = sqrt(fctdpl*fctdpl + s_cp*fctdpl)
					end
					log_str(size(log_str,1) + 1,:) = "N_p(ii,2) =" + string(N_p(ii,2))+"  M_p(ii) =" + string(M_p(ii))+"  Sb_tot =" + string(Sb_tot)+"  s_cp =" + string(s_cp)+"  tcp_p =" + string(tcp_p)
					if ~(((s_cp > 0.3*fck(i)) & (tcp_p < fcvd/10)) | ((s_cp <= 0.3*fck(i)) & (tcp_p < fcvd)))
						besoin_arme(ii,2) = %t
					end
				end
				
			end // for: incrément des éléments du haut en bas V_p(ii)
			
		end // if: vérification armatures transversales ELU
		
		// ================================================================================================================
		// Vérification s'il y a résistance au pointe?
		// Si, oui, vérifier niveau ancrage: min( niveau résistance au pointe nulle, niveau 1/2 ou 2/3 distance aux autres pieux)
		// ================================================================================================================
		if couchei(size(couchei,"r"),15) == 0 then
			gamma_ca = 1
		else
			gamma_ca = gamma_craie(j)
		end
		Np_temp = frottement(couchei, pieux, el, alpha(j), gamma_ca)
		pointe(i) = pointe(i) | Np_temp(size(Np_temp,1),2) < efforts(2) 
		log_str = disp_log(log_str,"Vérification s il y a résistance au pointe?")
		log_str = disp_log(log_str,"Résistance de pointe ? " + string(pointe(i)) + " max(Np_temp) =" + string(Np_temp(size(Np_temp,1),2)) + "MN et FV = " + string(efforts(2)) + "MN")
		
		combi_pdf(NOM(i) + "_pas_" + string(iii) + "_Cas_" + string(j),M_p, V_p, N_p, x_p, z_p, couchei, pieux, efforts, el)

	end // Combinaisons
	
	// CONCLUSION
	log_str = disp_log(log_str, "==========================================================================================")
	log_str = disp_log(log_str, "******************************************************************************************")
	log_str = disp_log(log_str, "Conclusion pour le " + string(iii) + " pas de calcul")
	iii = iii + 1
	log_str = disp_log(log_str, "Armatures longitudinales maximales retenue  pour le pieu " + NOM(i) + " de diamètre " + string(phi(i)) + "m (diamètre initial " + string(phi_ini) + "m) :    " + string(n_bars3) + "HA" + string(d_bars3))
	log_str = disp_log(log_str, "Armatures longitudinales minimales sont valables à partir du niveau   " + string(N_p(niv_arm_mini,1)) + "  :    " + string(n_bars) + "HA" + string(d_bars))
	log_str = disp_log(log_str, "Armatures transversales maximales retenue  pour le pieu " + NOM(i) + " de diamètre " + string(phi(i)) + "m (diamètre initial " + string(phi_ini) + "m) :    HA" + string(dt_bars3) + " e=" + string(et_bars3)+"mm")
	
	log_str = disp_log(log_str, "Niveau N_p M_p V_p Armatures transversales : Besoin armatures ")
	log_str = log_matrix(%f,log_str,[x_p N_p(:,2) M_p V_p dt_bars2 et_bars2 besoin_arme])
	log_str = disp_log(log_str,"Déplacement maximal en tête à ELS (cm): " + string(dep_tete*100))
	
	log_str = disp_log(log_str,"Résistance de pointe ? " + string(pointe(i)))
	log_str = disp_log(log_str, "******************************************************************************************")
	log_str = disp_log(log_str, "==========================================================================================")
	
	end // Pas de calcul
	
	dep_tete_v(i) = dep_tete
	
	n_bars3_v(i) = n_bars3
	d_bars3_v(i) = d_bars3

	dt_bars3_v(i) = dt_bars3
	et_bars3_v(i) = et_bars3
				
	niv_arm_mini_v(i) = N_p(niv_arm_mini,1)
	
	st_bars_temp = dt_bars2.*dt_bars2./et_bars2
	[st_bars_max ist_bars_max] = max(st_bars_temp)
	j = ist_bars_max
	while j < length(size(N_p,1)) & dt_bars2(j)*dt_bars2(j)/et_bars2(j) > arm_mini(phi(i),14)*arm_mini(phi(i),14)/arm_mini(phi(i),16)
		j = j + 1
	end
	niv_armt_mini_v(i) = N_p(j,1)
	
	if phi(i) < 0.4 then
		log_str = disp_log(log_str, "Le diamètre est inférieur à 400 mm => Le pieu doit être armé sur toute la hauteur")
	end
	
	log_str = disp_log(log_str, "******************************************************************************************")
	log_str = disp_log(log_str, "==========================================================================================")
	
	file_log(NOM(i),log_str)
	log_str ="";
	


	
end // Pieux
*/

for i = 1:length(X)
	
	maille_raideur = 10
	FV_max_extreme = 100	// t
	FH_max_extreme = 20	// t
	// Calculer la raideur verticale (Frank et Zhao NF P 94-262 §L.3)
	FV_max = max(max(FV(i,:)),-min(FV(i,:)),20)
	// Calculer la raideur horizontale 
		// Initialisation des efforts
	FH_max = max(max(FH(i,:)),-min(FH(i,:)),FH_max_extreme)
	
		// Raideur instantanée (court terme)
	Ebb = 20000	// MPa
	[pieux, couchei, el, i_phi, n_bars, d_bars, e_bars, niv_arm_mini, aciers, i_dia, dt_bars, et_bars, i_diat, niv_armt_mini, besoin_arme, niv_compression] = pieux_ini(couche, raideur, h_element, arm_mini, bars, fck(i), PROFIL(i), phi(i), niv_sup(i), niv_eff(i), niv_inf(i), Ebb);
	for j = 1:maille_raideur
		efforts = [niv_sup(i) 0.0 j*FH_max/100/10 0.0]
//		disp(efforts)
		// Application des efforts en tête
		el = effort_ext(el, efforts)
		[M_p, V_p, x_p, z_p, N_p, besoin_arme, niv_compression] = solli_pieu(couchei, pieux, el, h_element, efforts, besoin_arme, distance(i))
//		disp(z_p')
		Raideur_instant(j) = efforts(3) / z_p(1)
	end

		// Raideur en service (longue terme)
	Ebb = 10000	// MPa
	[pieux, couchei, el, i_phi, n_bars, d_bars, e_bars, niv_arm_mini, aciers, i_dia, dt_bars, et_bars, i_diat, niv_armt_mini, besoin_arme, niv_compression] = pieux_ini(couche, raideur_s, h_element, arm_mini, bars, fck(i), PROFIL(i), phi(i), niv_sup(i), niv_eff(i), niv_inf(i), Ebb);
	for j = 1:maille_raideur
		efforts = [niv_sup(i) 0.0 j*FH_max/100/10 0.0]
//		disp(efforts)
		// Application des efforts en tête
		el = effort_ext(el, efforts)
		[M_p, V_p, x_p, z_p, N_p, besoin_arme, niv_compression] = solli_pieu(couchei, pieux, el, h_element, efforts, besoin_arme, distance(i))
//		disp(z_p')
		Raideur_service(j) = efforts(3) / z_p(1)
	end
//	disp(Raideur_instant)
//	disp(Raideur_service)
	
	clf
	f = figure("visible","off", "figure_size", [screensize_px(3), screensize_px(4)], "background", color("white"))
	plot((1:1:maille_raideur)'.*FH_max/100/10, Raideur_instant.*100, 'k', (1:1:maille_raideur)'.*FH_max/100/10, Raideur_service.*100, '--b')
	title("Raideur horizontale t/m");
	legend(["Raideur instantanée"; "Raideur à longue terme"], "in_upper_left");
	
	set(gca(),"grid",[1 1])
	save_pdf(gcf(), NOM(i) + "_Raideur horizontale")
end

/*

[X, Y, phi, n_pieux, niv_sup, niv_eff, niv_inf, NOM, PROFIL, FV, FH, MM, distance, n_bars3_v, d_bars3_v, dt_bars3_v, et_bars3_v, niv_arm_mini_v, niv_armt_mini_v, pointe, dep_tete_v, isarr_v, taux_arr_v, fck, i_pieux_v] = dispo_pieux(X, Y, phi, n_pieux, niv_sup, niv_eff, niv_inf, NOM, PROFIL, FV, FH, MM, rot_pieux, distance, n_bars3_v, d_bars3_v, dt_bars3_v, et_bars3_v, niv_arm_mini_v, niv_armt_mini_v, pointe, dep_tete_v, isarr_v, taux_arr_v, fck, i_pieux_v)



// ================================================================================================================
// VERIFICATION DE LA STABILITE (ARRACHEMENT)
// ================================================================================================================

log_str = disp_log(log_str,"Début de vérification UPL (stabilité à arrachement)")
for i = 1:length(X)
	
	isarr_v(i) = %f
	taux_arr_v(i) = 0
	
	log_str = disp_log(log_str, "==========================================================================================")
	log_str = disp_log(log_str,"Pieu " + NOM(i) + " en processus de vérification UPL (stabilité à arrachement)")
	
	Ebb = 20000 // MPa
	
	[pieux, couchei, el, i_phi, n_bars, d_bars, e_bars, niv_arm_mini, aciers, i_dia, dt_bars, et_bars, i_diat, niv_armt_mini, besoin_arme, niv_compression] = pieux_ini(couche, raideur, h_element, arm_mini, bars, fck(i), PROFIL(i), phi(i), niv_sup(i), niv_eff(i), niv_inf(i), Ebb);
	
	for j = 13:14
		
		efforts = FV(i,j)/100  // N(MN)
		
		if efforts < -0.001
			log_str = disp_log(log_str,"Effort traction dans la combinaison n°" + string(j) + "est de " + string(efforts) + "MN, le carré arrachement est de " + string(distance(i)) + "m")
			// Phase définitive ou provisoire?
			def = 1 // 1: définitive;	0: provisoire
			gamma_st = 1.4 // 1.4 pour ELU et 1.15 pour ELA
			if j == 14 then
				gamma_st = 1.15
			end
			if def == 1 then
				gamma_phi = 1.25
				gamma_c = 1.25
			else
				gamma_phi = 1.25
				gamma_c = 1.4
			end
			
			// Ancrage dans la craie?
			if couchei(size(couchei,"r"),15) == 0 then
				gamma_ca = 1
			else
				gamma_ca = gamma_craie(j)
			end
			
			[frot, isarr, taux_temp] = arrachement("Arrachement du pieu n°" + NOM(i)+"_Cas_" + string(j),couchei, pieux, el, alpha(j), gamma_ca, efforts, distance(i), distance(i), def, h_element, gamma_st, gamma_phi, gamma_c, %t)
			if isarr then
				isarr_v(i) = %t
				taux_arr_v(i) = max(taux_arr_v(i), taux_temp)
			end
		else
			log_str = disp_log(log_str,"Pas effort traction dans la combinaison n°" + string(j))
		end
	end
	log_str = disp_log(log_str, "==========================================================================================")
	log_str = disp_log(log_str, "******************************************************************************************")
	log_str = disp_log(log_str,"Risque arrachement du pieu " + NOM(i) + " de diamètre " + string(phi(i)) + "(m) : " + string(isarr_v(i))+ " taux : " + string(taux_arr_v(i)) + "%")
	log_str = disp_log(log_str, "******************************************************************************************")
	log_str = disp_log(log_str, "==========================================================================================")
end

schema_recap(X, Y, paroi, phi, NOM, taux_arr_v, "Taux Arrachement suivant §10.3 de NF P 94-262", "Arrachement")


clf
f = figure("visible","off", "figure_size", [screensize_px(3), screensize_px(4)], "background", color("white"))
plot(X,Y,'y','LineStyle','none','marker','+','markersiz',9)

plot(paroi(:,1),paroi(:,2))

for i = 1:length(X)
	cercle(X(i), Y(i), phi(i)/2)
	xstring(X(i)+0.5, Y(i)-1,string(phi(i)))
	gce().font_size = 1;
	gce().font_foreground=color("navy blue");
	xstring(X(i)+0.5, Y(i),NOM(i))
	gce().font_size = 1;
	
	//plot(X,Y,'y','LineStyle','none','marker','o','markersiz',9)
end

// Effet de groupe
effet_groupe(X, Y, phi, NOM, distance)

save_pdf(gcf(), "Effet de groupe")

log_str = disp_log(log_str,"Fin de vérification")

file_log("STAB",log_str)

// Résumé des résultats
// Prendre le distance le plus petit dans l'appui
j = 0
for i = 1:n_appuis
	if n_pieux(i) > 1 then
		distance_min = max(distance)
		k = 0
		while k < n_pieux(i)-1
			k = k+1
			j = j+1
			distance_min = min(distance_min, distance(n_appuis+j))
		end
		distance_min_v(i) = min(distance_min, distance(i))
	else
		distance_min_v(i) = distance(i)
	end
end
j = 0
for i = 1:n_appuis
	if n_pieux(i) > 1 then
		distance_min = max(distance)
		k = 0
		while k < n_pieux(i)-1
			k = k+1
			j = j+1
			distance_min_v(n_appuis+j) = distance_min_v(i)
		end
	end
end

// Vérification impact de pointe
log_str = disp_log(log_str,"Vérification impact de pointe")
for i = 1:length(X)
	n_pointe_v(i) = 0
	distance_temp = zeros(length(X),1)
	niv_temp = ones(length(X),1)
//	if pointe(i) then
		while distance_temp < niv_temp/impact_pointe*1.0001
			for j = 1:length(X)
				distance_temp(j) = sqrt((X(i)-X(j))^2 + (Y(i)-Y(j))^2)
				niv_temp(j) = abs(niv_inf(j) - niv_inf(i))
				if distance_temp(j) < niv_temp(j)/impact_pointe then
					n_pointe_v(i) = j
					if niv_inf(j)>niv_inf(i) then
						// Cas 1 : pieu i inférieur pieu j => basser pieu j
						niv_inf(j) = niv_inf(i) + distance_temp(j)*impact_pointe
					else
						// Cas 2 : pieu j inférieur pieu i => basser pieu i
						niv_inf(i) = niv_inf(j) + distance_temp(j)*impact_pointe
					end
				end
			end
		end
//	end
end

schema_recap(X, Y, paroi, phi, NOM, niv_inf, "Niveau inférieur des pieux","Niv_inf")

print_log('RECAP',[i_pieux_v phi n_bars3_v, d_bars3_v, dt_bars3_v, et_bars3_v, niv_arm_mini_v, niv_armt_mini_v, pointe, dep_tete_v, isarr_v, distance_min_v niv_inf])

*/

//clear
