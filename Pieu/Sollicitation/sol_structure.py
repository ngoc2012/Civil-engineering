# -*- coding: utf-8 -*-

# function [M, V, x, z, w, n] = sol_structure(couche, pieux, el, efforts)
def sol_structure(couche, pieux, el, efforts):
	
	# M - Moment
	# V - Effort tranchant
	# n - nombre de boucles de calculs
	
	# Déplacements limite
	dep_lim = 1
	dep_max = 0

	el = raideur_element(el, couche, pieux, zeros(size(el,"r"),1))
	
	#disp(el)
	[x, z, w, M, V] = phase(couche, pieux, efforts, el)
	
	# ================== CALCUL 2EME ORDRE ==========================
	z1 = z
	M1 = M
	V1 = V
	
	z0 = 0
	
	n = 0
	nmax = 100	# nombre de boucle maximal
	
	# Efforts en tête initials
	efforts_ini = efforts
	dep_mini = 0.001 # Déplacement minimal pour prendre en compte du moment
	
	while abs(z(1)-z0)>0.0001 & n < nmax & dep_max < dep_lim
		n = n + 1
		z0 = z(1)
		
		# Incrément du moment
		efforts(4) = efforts_ini(4) + efforts(2)*z(1)
		
		el = raideur_element(el, couche, pieux, z)
		
		[x, z, w, M, V] = phase(couche, pieux, efforts, el)
		
		if n == nmax-1 then
			disp("Non convergence")
		end
		
	end
	
	
	# Commentaires:
	# - Moment positive => déplacement positive
	# - Effort horizontal positive  => déplacement positive
	
endfunction
