function moy = average(X)
	moy = sum(X)/length(X)
endfunction
function M = array_incre(N)
	M(1) = N(1)
	for i =2:1:length(N)
		M(i) = N(i) + M(i-1)
	end
endfunction
function [x_point, y_point] = point_in_line(L, x_line_1, y_line_1, x_line_2, y_line_2)
	// Point à une distance L du start point
	LLine = sqrt((x_line_1 - x_line_2)^2 + (y_line_1 - y_line_2)^2)
	for i =1:length(L)
		x_point(i) = x_line_1 + (x_line_2 - x_line_1)*L(i)/LLine
		y_point(i) = y_line_1 + (y_line_2 - y_line_1)*L(i)/LLine
	end
endfunction
function [x_p_1, y_p_1, x_p_2, y_p_2, L] = points_milieu(x_point_1, y_point_1, x_point_2, y_point_2, x_point_3, y_point_3, x_point_4, y_point_4)
	
	xv_1_max = max(x_point_1, x_point_2)
	xv_1_min = min(x_point_1, x_point_2)
	yv_1_max = max(y_point_1, y_point_2)
	yv_1_min = min(y_point_1, y_point_2)
	[x_point_3, y_point_3] = point_project_line(x_point_3, y_point_3, x_point_1, y_point_1, x_point_2, y_point_2)
	[x_point_4, y_point_4] = point_project_line(x_point_4, y_point_4, x_point_1, y_point_1, x_point_2, y_point_2)
	xv_2_max = max(x_point_3, x_point_4)
	xv_2_min = min(x_point_3, x_point_4)
	yv_2_max = max(y_point_3, y_point_4)
	yv_2_min = min(y_point_3, y_point_4)
	
	x_p_1 = max(xv_1_min, xv_2_min)
	x_p_2 = min(xv_1_max, xv_2_max)
	y_p_1 = max(yv_1_min, yv_2_min)
	y_p_2 = min(yv_1_max, yv_2_max)
	L = sqrt(max(x_p_2 - x_p_1, 0)^2+max(y_p_2 - y_p_1, 0)^2)
endfunction
function [x_project, y_project] = point_project_line(x_point, y_point, x_line_1, y_line_1, x_line_2, y_line_2)
	// Projection d'un point sur une ligne
	// Vector chi phuong point 1 et 2
	xv_line = x_line_1 - x_line_2
	yv_line = y_line_1 - y_line_2
	
	x_project = (xv_line*xv_line*x_point + yv_line*yv_line*x_line_2+xv_line*yv_line*(y_point-y_line_2))/(xv_line*xv_line + yv_line*yv_line)
	y_project = (yv_line*yv_line*y_point + xv_line*xv_line*y_line_2+xv_line*yv_line*(x_point-x_line_2))/(xv_line*xv_line + yv_line*yv_line)
	
endfunction
function dis_p_l = distance_point_line(x_point_1, y_point_1, x_line_1, y_line_1, x_line_2, y_line_2)
	xv_line = x_line_1 - x_line_2
	yv_line = y_line_1 - y_line_2
	dis_p_l = abs(yv_line*x_point_1 - xv_line*y_point_1 -(yv_line*x_line_1 - xv_line*y_line_1))/sqrt(xv_line*xv_line+yv_line*yv_line)
endfunction
function dis_p_p = distance_point_point(x_point_1, y_point_1, x_point_2, y_point_2)
	dis_p_p =  sqrt((x_point_1-x_point_2)^2 + (y_point_1-y_point_2)^2)
endfunction
function angle_a = angle_lines(x_point_1, y_point_1, x_point_2, y_point_2, x_point_3, y_point_3, x_point_4, y_point_4)
	a1 = y_point_2 - y_point_1
	b1 = x_point_1 - x_point_2
	a2 = y_point_4 - y_point_3
	b2 = x_point_3 - x_point_4
	angle_a = acos(abs(a1*a2+b1*b2)/sqrt(a1*a1+b1*b1)/sqrt(a2*a2+b2*b2))
endfunction
function is_between = is_between_points(x_point, y_point, x_point_1, y_point_1, x_point_2, y_point_2)
	[x_point, y_point] = point_project_line(x_point, y_point, x_point_1, y_point_1, x_point_2, y_point_2)
	a1 = x_point - x_point_1
	a2 = y_point - y_point_1
	b1 = x_point - x_point_2
	b2 = y_point - y_point_2
	if (a1*b1+a2*b2) > 0.0001 then
		is_between = %f
	else
		is_between = %t
	end
endfunction
function matrix_f = matrix_filtre(m, colonne, val)
	j = 0
	for i=1:size(m,1)
		if m(i, colonne)==val then
			j = j + 1
			matrix_f(j, :) = m(i, :)
		end
	end
endfunction
function schema_recap(X, Y, paroi, phi, NOM, mat_p, str_title, str_name)
	clf
	f = figure("visible","off", "figure_size", [screensize_px(3), screensize_px(4)], "background", color("white"))
	plot(X,Y,'y','LineStyle','none','marker','+','markersiz',9)

	plot(paroi(:,1),paroi(:,2))

	for i = 1:length(X)
		cercle(X(i), Y(i), phi(i)/2)
		xstring(X(i)+0.5, Y(i),NOM(i))
		gce().font_size = 1;
		xstring(X(i)+0.5, Y(i)-1,string(phi(i)))
		gce().font_size = 1;
		gce().font_foreground=color("navy blue");
		
		for j = 1:size(mat_p,2)
			xstring(X(i)+0.5, Y(i)-1 - j,string(mat_p(i,j)))
			gce().font_size = 1;
			gce().font_foreground=color("red");
		end
		
		//plot(X,Y,'y','LineStyle','none','marker','o','markersiz',9)
	end
	title(str_title)

	save_pdf(gcf(), str_name)

endfunction
function combi_pdf(str, M_p, V_p, N_p, x_p, z_p, couchei, pieux, efforts, el)
	
	// Initialement des valeurs
	x_p1 = el(:,2)
	x_p1(length(x_p1)+1) = el(length(x_p1),2) - el(length(x_p1),1)
	M_p1 = zeros(length(x_p1),1); V_p1 = M_p1; z_p1 = M_p1; w_p1 = M_p1; FV_p1 = 1
	
	el = raideur_element(el, couchei, pieux, zeros(size(el,"r"),1))
	if abs(efforts(3)) > 0.001 | abs(efforts(4)) > 0.001 then
		[x_p1, z_p1, w_p1, M_p1, V_p1, FV_p1] = phase(couchei, pieux, efforts, el)
	end
	
	clf
	f = figure("visible","off", "figure_size", [screensize_px(3), screensize_px(4)], "background", color("white"))
	// noir: déplacement (cm)) === bleue : moment(MNm) === rouge : effort tranchant(MN) === magenta : pression(MPa)
	plot(z_p*100, x_p, 'k', M_p, x_p,'b', V_p, x_p, 'r', N_p(:,2), x_p, 'm', z_p1*100, x_p1, '--k', M_p1, x_p1, '--b', V_p1, x_p1, '--r')
	title(str + " avec FV = " + string(efforts(2)) + "MN, FH = " + string(efforts(3)) + "MN, M = " + string(efforts(4)) + "MNm");
	legend(["Déplacement (2nd ordre)"; "Moment (2nd ordre)"; "Effort tranchant(2nd ordre)"; "Effort normal"; "Déplacement (1er ordre)"; "Moment (1er ordre)"; "Effort tranchant (1er ordre)"], "in_lower_right");
	
	set(gca(),"grid",[1 1])
	save_pdf(gcf(), str)
	
endfunction
function save_pdf(fig, str)
	dt=getdate()
	filename = figure_location + "\fig_" + str + "_" +string(dt(1))+"_"+string(dt(2))+"_"+string(dt(6))+"_"+string(dt(7))+"_"+string(dt(8))+"_"+string(dt(9))
	xs2pdf(fig,filename);
	close()
endfunction
function str = string_vector(v)
	str = ""
	for i=1:length(v)
		str = str + string(v(i)) + " "
	end
endfunction
function log_str = log_matrix(display, log_str,v)
	for i=1:size(v,1)
		str = ""
		for j=1:size(v,2)
			str = str + string(v(i,j)) + " "
		end
		log_str(size(log_str,1) + 1,:) = str
	end
	if display then
		disp(v)
	end
endfunction
function log_str = disp_log(log_str, str)
	disp(str)
	log_str(size(log_str,1) + 1,:) = str
endfunction
function file_log(str1, str)
	dt=getdate()
	write(log_location + "\log_" + str1 + "_" +string(dt(1))+"_"+string(dt(2))+"_"+string(dt(6))+"_"+string(dt(7))+"_"+string(dt(8))+"_"+string(dt(9))+".txt",str)
endfunction
function print_log(str, var)
	dt=getdate()
	fprintfMat(log_location + "\log_" + str + "_" +string(dt(1))+"_"+string(dt(2))+"_"+string(dt(6))+"_"+string(dt(7))+"_"+string(dt(8))+"_"+string(dt(9))+".txt",var)
endfunction
function k2 = calcul_k2(B, L)
	// NF P 94-262 §6.4.1 (6)
//	=SI(ET(IJ16>20*GK16;GK16<0,6);1,35-GK16/2;SI(IJ16>20*GK16;1,05;SI(GK16<0,6;1,3-GK16/2;1)))
	if L > (20*B) & B < 0.6 then
		k2 = 1.35-B/2
	elseif L > 20*B
		k2 = 1.05
	else
		k2 = 1.3-B/2
	end
endfunction
function S = rectangle_cercle(a,b,R)
	if R <= min(a,b)/2 then
		S = %pi*R*R
	elseif R >= sqrt(a*a/4+b*b/4)
		S = a*b
	elseif R <= max(a,b)/2
		a = min(a,b)
		S = %pi*R*R - 2*R*R*acos(a/2/R)+a*sqrt(R*R-a*a/4)
	else
		S = %pi*R*R - 2*R*R*acos(a/2/R)+a*sqrt(R*R-a*a/4)- 2*R*R*acos(b/2/R)+b*sqrt(R*R-b*b/4)
	end
endfunction
function cercle(x0, y0, R)
	theta=0:0.3:(2*%pi+0.3);
	x=x0+R*cos(theta);
	y=y0+R*sin(theta);
	plot(x,y)
endfunction
function [X, Y] = pieux_n(x0,y0,phi,n_pieux, rot_pieux)
	if n_pieux == 1 then
		X = x0
		Y = y0
	elseif n_pieux == 2 then
		X(1) = x0 - 1.5*phi*sin(%pi*rot_pieux/180)
		Y(1) = y0 + 1.5*phi*cos(%pi*rot_pieux/180)
		X(2) = x0 + 1.5*phi*sin(%pi*rot_pieux/180)
		Y(2) = y0 - 1.5*phi*cos(%pi*rot_pieux/180)
	elseif n_pieux == 3 then
		X(1) = x0 + 1.5*phi/cos(%pi/6)*cos(%pi*rot_pieux/180+%pi/2)
		Y(1) = y0 + 1.5*phi/cos(%pi/6)*sin(%pi*rot_pieux/180+%pi/2)
		X(2) = x0 + 1.5*phi/cos(%pi/6)*cos(%pi*rot_pieux/180-%pi*5/6)
		Y(2) = y0 + 1.5*phi/cos(%pi/6)*sin(%pi*rot_pieux/180-%pi*5/6)
		X(3) = x0 + 1.5*phi/cos(%pi/6)*cos(%pi*rot_pieux/180-%pi/3)
		Y(3) = y0 + 1.5*phi/cos(%pi/6)*sin(%pi*rot_pieux/180-%pi/3)
	elseif n_pieux == 4 then
		X(1) = x0 + 3/sqrt(2)*phi*cos(%pi*rot_pieux/180+%pi/4)
		Y(1) = y0 + 3/sqrt(2)*phi*sin(%pi*rot_pieux/180+%pi/4)
		X(2) = x0 + 3/sqrt(2)*phi*cos(%pi*rot_pieux/180+%pi*3/4)
		Y(2) = y0 + 3/sqrt(2)*phi*sin(%pi*rot_pieux/180+%pi*3/4)
		X(3) = x0 + 3/sqrt(2)*phi*cos(%pi*rot_pieux/180-%pi/4)
		Y(3) = y0 + 3/sqrt(2)*phi*sin(%pi*rot_pieux/180-%pi/4)
		X(4) = x0 + 3/sqrt(2)*phi*cos(%pi*rot_pieux/180-%pi*3/4)
		Y(4) = y0 + 3/sqrt(2)*phi*sin(%pi*rot_pieux/180-%pi*3/4)
	end
endfunction
function y = isin(x, M)
	// Vérifier si une valeur est dans la chaîne
    y = %f
	i = 1
	while (x <> M(i)) & (i < length(M))
		i = i + 1
	end
	
	if i==length(M) & x <> M(i) then
		y = %f
	else
		y = %t
	end
endfunction
function y = pos(x, M)
	// Vérifier si une valeur est dans la chaîne
    y = 0
	i = 1
	while (x <> M(i)) & (i < length(M))
		i = i + 1
	end
	y = i
	if i==length(M) & x <> M(i) then
		y = 0
    else
        y = i
	end
endfunction
function m = nbars_c(n)
    while ~(((pmodulo(n,2) == 0) & (pmodulo(n,3) == 0)) | (pmodulo(n,4) == 0))
        n = n + 1
    end
	m = n
endfunction
