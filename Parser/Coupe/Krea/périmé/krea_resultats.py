# -*- coding: utf-8 -*-



# Sub DONNEES_PAROI_KREA()
	
# 	Dim wb, src As Object
# 	wb = ThisComponent
    
#     Coupes = wb.Sheets.getByName("Coupes")
#     Paroi = wb.Sheets.getByName("Paroi")
    
# 	status1 = Coupes.getCellRangeByName("B1")
	
#     Dim NomFic As String
    
    
#     Dim FileNo, lineNo, nEcr As Integer
	
#     Dim nombredesphases As Integer
#     Dim nombredesniveaux As Integer
#     Dim niveaumax, niveaumin As Single
    
#     ' Open file (reading mode)
# 	' Establish free file handle
# 	FileNo = Freefile
	
# 	NomFic = Paroi.getCellRangeByName("B4").String & "\" & Paroi.getCellRangeByName("B3").String & "_SYNTHESE.xml"
	
# 	status1.String = "Reading file :" & NomFic
	
# 	Open (NomFic) For Input As FileNo
	
# 	nombredesphases = 0
# 	Dim txt as String
# 	' Check whether file end has been reached
# 	Do While not eof(FileNo)
# 		' Read line 
# 		Line Input #FileNo, CurrentLine  
		
# 		txt = synKREA(CurrentLine, "NumeroPhase")
# 		If txt <> "" then
# 			nombredesphases = CInt(txt)
# 		End If
		
# 	Loop

# 	Close #FileNo               ' Close file
	
	
# 	 'Nombre des phases
#     Paroi.getCellRangeByName(Paroi.getCellRangeByName("C13").String).Value = nombredesphases
	
# 	status1.String = "Reloading sheets ..."
# 	wb.calculateAll()
    

#     'Les colonne des valeurs
#     ColonneMoment = Paroi.getCellRangeByName("B36").String
#     ColonneET = Paroi.getCellRangeByName("B37").String
#     ColonneD = Paroi.getCellRangeByName("B40").String
    
#     ' Conversion d'unité
#     'Unite = Paroi.getCellRangeByName("C31").Value
#     Unite = 0.1
    
#     ' Coef ELU
#     Paroi.getCellRangeByName("C32").Value = 1.0
    
#     ' Les états limite
#     r = Paroi.getCellRangeByName(Paroi.getCellRangeByName("B43").String)
    
#     For i = 0 To (nombredesphases-1)
#         EtatELU(i) = r.DataArray(i)(0)
#     Next
    
#     r = Paroi.getCellRangeByName(Paroi.getCellRangeByName("B44").String)
#     For i = 0 To (nombredesphases-1)
#         EtatELS(i) = r.DataArray(i)(0)
#     Next
    
#     r = Paroi.getCellRangeByName(Paroi.getCellRangeByName("B45").String)
#     For i = 0 To (nombredesphases-1)
#         EtatELA(i) = r.DataArray(i)(0)
#     Next
    
#     r = Paroi.getCellRangeByName(Paroi.getCellRangeByName("B46").String)
#     For i = 0 To (nombredesphases-1)
#         EtatPERSO(i) = r.DataArray(i)(0)
#     Next
    
#     ' Les niveaux des appuis (butons et tirants)
#     r = Paroi.getCellRangeByName(Paroi.getCellRangeByName("C26").String)
    
#     nobuton = r.Columns.Count

#     'msgbox nobuton
    
#     'Nombre des niveaux
#     'nombredesniveaux = Paroi.getCellRangeByName(Paroi.getCellRangeByName("C14").String).Value
#     'niveaumax = Paroi.getCellRangeByName(Paroi.getCellRangeByName("C10").String).Value
#     'niveaumin = Paroi.getCellRangeByName(Paroi.getCellRangeByName("C11").String).Value

#     dELU_TETE = 0
#     dELU_TRAVEE = 0
#     dELS_TETE = 0
#     dELS_TRAVEE = 0
#     dELA_TETE = 0
#     dELA_TRAVEE = 0
#     dPERSO_TETE = 0
#     dPERSO_TRAVEE = 0


# 	Dim paroiNo(2), nLignes as Integer
	
# 	Dim iPhase(5000), k_KREA(5000), i_KREA(5000), j_KREA(5000) as Integer 
# 	Dim Z_KREA(5000), ry(5000), wx(5000), M_KREA(5000), V_KREA(5000) as Single
	
	
# 	nombredesniveaux = 0
# 	niveaumax = -10000.0
# 	niveaumin = 10000.0
	
# 	' ===============================================================
# 	' ========================= ELS, ELA,============================
# 	NomFic = Paroi.getCellRangeByName("B4").String & "\" & Paroi.getCellRangeByName("B3").String & "\01-KR_ELS_Wall.txt"
	
# 	status1.String = "Reading file :" & NomFic
	
# 	lineNo = 0
# 	nEcr = 0
	
# 	FileNo = Freefile
# 	Open (NomFic) For Input As FileNo
# 	' Check whether file end has been reached
# 	Do While not eof(FileNo)
# 		' Read line 
# 		Line Input #FileNo, CurrentLine  
		
		
# 		ss = splitStr(CurrentLine, " ", 45) 
		
# 		If CInt(ss(3)) = 0 then
			
# 			paroiNo(nEcr) = CInt(ss(0))
# 			nLignes(nEcr) = CInt(ss(1))
# 			nombredesniveaux = nLignes(nEcr)/2
# 			nEcr = nEcr + 1
			
# 		Else
			
# 			iPhase(lineNo) = CInt(ss(0))
# 			k_KREA(lineNo) = CInt(ss(1))
# 			i_KREA(lineNo) = CInt(ss(2))
# 			j_KREA(lineNo) = CInt(ss(3))
# 			Z_KREA(lineNo) = CSng(ss(4))
# 			ry(lineNo) = CSng(ss(5))
# 			wx(lineNo) = CSng(ss(6))
# 			M_KREA(lineNo) = CSng(ss(7))
# 			V_KREA(lineNo) = CSng(ss(8))
			
# 			niveaumax = max(niveaumax, Z_KREA(lineNo))
# 			niveaumin = min(niveaumin, Z_KREA(lineNo))
			
#             i = i_KREA(lineNo) - 1
#             niveaux(i) = Z_KREA(lineNo)
#             ' ================ ELS =================
            
#             coef = EtatELS(iPhase(lineNo)-1)
            
#             If abs(coef) > 0 then
            
# 	            ' DEPLACEMENT
# 		        If (abs(wx(lineNo)*coef) > dELS_TETE) and (i_KREA(lineNo) = 1) Then
# 		        	dELS_TETE = abs(wx(lineNo)*coef)
# 		       	End If
		       	
# 		       	If (abs(wx(lineNo)*coef) > dELS_TRAVEE) and (i_KREA(lineNo) > 1) Then
# 		        	dELS_TRAVEE = abs(wx(lineNo)*coef)
# 		       	End If

		       	
# 		       	' MOMENT
# 		        If (M_KREA(lineNo)*coef < MELS_MIN(i)) Then
# 		        	MELS_MIN(i) = M_KREA(lineNo)*coef
# 		       	End If
		       	
# 		       	If (M_KREA(lineNo)*coef > MELS_MAX(i)) Then
# 		        	MELS_MAX(i) = M_KREA(lineNo)*coef
# 		       	End If
		       	
	       	
# 	       	End If
	        
# 	        ' ================ ELA =================
	        
# 	        coef = EtatELA(iPhase(lineNo)-1)
	        
# 			If abs(coef) > 0 then
            
# 	            ' DEPLACEMENT
# 		       	If (abs(wx(lineNo)*coef) > dELA_TETE) and (i_KREA(lineNo) = 1) Then
# 		        	dELA_TETE = abs(wx(lineNo)*coef)
# 		       	End If
		       	
# 		       	If (abs(wx(lineNo)*coef) > dELA_TRAVEE) and (i_KREA(lineNo) > 1) Then
# 		        	dELA_TRAVEE = abs(wx(lineNo)*coef)
# 		       	End If

# 				' EFFORT TRANCHANT
# 		        If (V_KREA(lineNo)*coef < VELA_MIN(i)) Then
# 		        	VELA_MIN(i) = V_KREA(lineNo)*coef
# 		       	End If
		       	
# 		       	If (V_KREA(lineNo)*coef > VELA_MAX(i)) Then
# 		        	VELA_MAX(i) = V_KREA(lineNo)*coef
# 		       	End If
		       	
# 		       	' MOMENT
# 		        If (M_KREA(lineNo)*coef < MELA_MIN(i)) Then
# 		        	MELA_MIN(i) = M_KREA(lineNo)*coef
# 		       	End If
		       	
# 		       	If (M_KREA(lineNo)*coef > MELA_MAX(i)) Then
# 		        	MELA_MAX(i) = M_KREA(lineNo)*coef
# 		       	End If
		       	
	       	
# 	       	End If
	       	
# 	       	' Il n'y a pas de vérification de déplacement à l'ELU
# 	       	coef = EtatELU(iPhase(lineNo)-1)
            
#             If abs(coef) > 0 then
# 	       		' DEPLACEMENT
# 		        If (abs(wx(lineNo)*coef) > dELU_TETE) and (i_KREA(lineNo) = 1) Then
# 		        	dELU_TETE = abs(wx(lineNo)*coef)
# 		       	End If
		       	
# 		       	If (abs(wx(lineNo)*coef) > dELU_TRAVEE) and (i_KREA(lineNo) > 1) Then
# 		        	dELU_TRAVEE = abs(wx(lineNo)*coef)
# 		       	End If
		       	
# 		    End If
		    
# 		    coef = EtatPERSO(iPhase(lineNo)-1)
	        
# 			If abs(coef) > 0 then
            
# 	            ' DEPLACEMENT
# 		       	If (abs(wx(lineNo)*coef) > dPERSO_TETE) and (i_KREA(lineNo) = 1) Then
# 		        	dPERSO_TETE = abs(wx(lineNo)*coef)
# 		       	End If
		    	
# 		    	If (abs(wx(lineNo)*coef) > dPERSO_TRAVEE) and (i_KREA(lineNo) > 1) Then
# 		        	dPERSO_TRAVEE = abs(wx(lineNo)*coef)
# 		       	End If
		       	
# 		    End If
		    
# 			lineNo = lineNo + 1
# 		End If
# 	Loop

	 
# 	Close #FileNo               ' Close file
	
# 	Paroi.getCellRangeByName(Paroi.getCellRangeByName("C10").String).Value = niveaumax
#     Paroi.getCellRangeByName(Paroi.getCellRangeByName("C11").String).Value = niveaumin
#     Paroi.getCellRangeByName(Paroi.getCellRangeByName("C14").String).Value = nombredesniveaux
    
#     'Msgbox niveaumax & " | " & niveaumin & " | " & nombredesniveaux
# 	' ===============================================================
# 	' ========================= ELU, PERSO ============================
# 	NomFic = Paroi.getCellRangeByName("B4").String & "\" & Paroi.getCellRangeByName("B3").String & "\03-KR_ELU_MISS_Wall.txt"
	
# 	lineNo = 0
# 	nEcr = 0
	
# 	status1.String = "Reading file :" & NomFic
	
# 	FileNo = Freefile
# 	Open (NomFic) For Input As FileNo
# 	' Check whether file end has been reached
# 	Do While not eof(FileNo)
# 		' Read line 
# 		Line Input #FileNo, CurrentLine
		
# 		ss = splitStr(CurrentLine, " ", 45) 
		
# 		If CInt(ss(3)) = 0 then
			
# 			paroiNo(nEcr) = CInt(ss(0))
# 			nLignes(nEcr) = CInt(ss(1))
# 			'nombredesniveaux = nLignes(nEcr)/2
# 			nEcr = nEcr + 1
			
# 		Else
			
# 			iPhase(lineNo) = CInt(ss(0))
# 			k_KREA(lineNo) = CInt(ss(1))
# 			i_KREA(lineNo) = CInt(ss(2))
# 			j_KREA(lineNo) = CInt(ss(3))
# 			Z_KREA(lineNo) = CSng(ss(4))
# 			M_KREA(lineNo) = CSng(ss(5))
# 			V_KREA(lineNo) = CSng(ss(6))

#             i = i_KREA(lineNo) - 1
            
#             ' ================ ELU =================
            
#             coef = EtatELU(iPhase(lineNo)-1)
            
#             If abs(coef) > 0 then

# 		       	' MOMENT
# 		        If (M_KREA(lineNo)*coef < MELU_MIN(i)) Then
# 		        	MELU_MIN(i) = M_KREA(lineNo)*coef
# 		       	End If
		       	
# 		       	If (M_KREA(lineNo)*coef > MELU_MAX(i)) Then
# 		        	MELU_MAX(i) = M_KREA(lineNo)*coef
# 		       	End If
		       	
	       	
# 	       	End If
	        
# 	        ' ================ PERSO =================
	        
# 	        coef = EtatPERSO(iPhase(lineNo)-1)
	        
# 			If abs(coef) > 0 then


# 				' EFFORT TRANCHANT
# 		        If (V_KREA(lineNo)*coef < VPERSO_MIN(i)) Then
# 		        	VPERSO_MIN(i) = V_KREA(lineNo)*coef
# 		       	End If
		       	
# 		       	If (V_KREA(lineNo)*coef > VPERSO_MAX(i)) Then
# 		        	VPERSO_MAX(i) = V_KREA(lineNo)*coef
# 		       	End If
		       	
# 		       	' MOMENT
# 		        If (M_KREA(lineNo)*coef < MPERSO_MIN(i)) Then
# 		        	MPERSO_MIN(i) = M_KREA(lineNo)*coef
# 		       	End If
		       	
# 		       	If (M_KREA(lineNo)*coef > MPERSO_MAX(i)) Then
# 		        	MPERSO_MAX(i) = M_KREA(lineNo)*coef
# 		       	End If
		       	
	       	
# 	       	End If
	       	
# 			lineNo = lineNo + 1
# 		End If
# 	Loop

	 
# 	Close #FileNo               ' Close file

#     status1.String = "Write to sheet 'Paroi'"
    
#     For i = 0 To nombredesniveaux + 100
#         If i >= nombredesniveaux Then
#         ' Niveaux
#         Paroi.getCellRangeByName(Paroi.getCellRangeByName("B35").String & (11 + i)).Value = ""
#         ' Effort tranchants minimaux à l'ELU non pondéré
#         Paroi.getCellRangeByName(Paroi.getCellRangeByName("D48").String & (11 + i)).Value = ""
#         ' Effort tranchants maximaux à l'ELU non pondéré
#         Paroi.getCellRangeByName(Paroi.getCellRangeByName("D49").String & (11 + i)).Value = ""
#         ' Effort tranchants minimaux à l'ELS non pondéré
#         Paroi.getCellRangeByName(Paroi.getCellRangeByName("D50").String & (11 + i)).Value = ""
#         ' Effort tranchants maximaux à l'ELS non pondéré
#         Paroi.getCellRangeByName(Paroi.getCellRangeByName("D51").String & (11 + i)).Value = ""
#         ' Effort tranchants minimaux à l'ELA non pondéré
#         Paroi.getCellRangeByName(Paroi.getCellRangeByName("D52").String & (11 + i)).Value = ""
#         ' Effort tranchants maximaux à l'ELA non pondéré
#         Paroi.getCellRangeByName(Paroi.getCellRangeByName("D53").String & (11 + i)).Value = ""
        
#         ' Moment minimaux à l'ELU non pondéré
#         Paroi.getCellRangeByName(Paroi.getCellRangeByName("D57").String & (11 + i)).Value = ""
#         ' Moment maximaux à l'ELU non pondéré
#         Paroi.getCellRangeByName(Paroi.getCellRangeByName("D58").String & (11 + i)).Value = ""
#         ' Moment minimaux à l'ELS non pondéré
#         Paroi.getCellRangeByName(Paroi.getCellRangeByName("D59").String & (11 + i)).Value = ""
#         ' Moment maximaux à l'ELS non pondéré
#         Paroi.getCellRangeByName(Paroi.getCellRangeByName("D60").String & (11 + i)).Value = ""
#         ' Moment minimaux à l'ELA non pondéré
#         Paroi.getCellRangeByName(Paroi.getCellRangeByName("D61").String & (11 + i)).Value = ""
#         ' Moment maximaux à l'ELA non pondéré
#         Paroi.getCellRangeByName(Paroi.getCellRangeByName("D62").String & (11 + i)).Value = ""
#         ' Moment minimaux à PERSO non pondéré
#         Paroi.getCellRangeByName(Paroi.getCellRangeByName("D55").String & (11 + i)).Value = ""
#         ' Moment maximaux à PERSO non pondéré
#         Paroi.getCellRangeByName(Paroi.getCellRangeByName("D56").String & (11 + i)).Value = ""
#         Else
#         ' Niveaux
#         Paroi.getCellRangeByName(Paroi.getCellRangeByName("B35").String & (11 + i)).Value = niveaux(i)
#         ' Effort tranchants minimaux à l'ELU non pondéré
#         Paroi.getCellRangeByName(Paroi.getCellRangeByName("D48").String & (11 + i)).Value = VELU_MIN(i) * Unite
#         ' Effort tranchants maximaux à l'ELU non pondéré
#         Paroi.getCellRangeByName(Paroi.getCellRangeByName("D49").String & (11 + i)).Value = VELU_MAX(i) * Unite
#         ' Effort tranchants minimaux à l'ELS non pondéré
#         Paroi.getCellRangeByName(Paroi.getCellRangeByName("D50").String & (11 + i)).Value = VELS_MIN(i) * Unite
#         ' Effort tranchants maximaux à l'ELS non pondéré
#         Paroi.getCellRangeByName(Paroi.getCellRangeByName("D51").String & (11 + i)).Value = VELS_MAX(i) * Unite
#         ' Effort tranchants minimaux à l'ELA non pondéré
#         Paroi.getCellRangeByName(Paroi.getCellRangeByName("D52").String & (11 + i)).Value = VELA_MIN(i) * Unite
#         ' Effort tranchants maximaux à l'ELA non pondéré
#         Paroi.getCellRangeByName(Paroi.getCellRangeByName("D53").String & (11 + i)).Value = VELA_MAX(i) * Unite
        
#         ' Moment minimaux à l'ELU non pondéré
#         Paroi.getCellRangeByName(Paroi.getCellRangeByName("D57").String & (11 + i)).Value = MELU_MIN(i) * Unite
#         ' Moment maximaux à l'ELU non pondéré
#         Paroi.getCellRangeByName(Paroi.getCellRangeByName("D58").String & (11 + i)).Value = MELU_MAX(i) * Unite
#         ' Moment minimaux à l'ELS non pondéré
#         Paroi.getCellRangeByName(Paroi.getCellRangeByName("D59").String & (11 + i)).Value = MELS_MIN(i) * Unite
#         ' Moment maximaux à l'ELS non pondéré
#         Paroi.getCellRangeByName(Paroi.getCellRangeByName("D60").String & (11 + i)).Value = MELS_MAX(i) * Unite
#         ' Moment minimaux à l'ELA non pondéré
#         Paroi.getCellRangeByName(Paroi.getCellRangeByName("D61").String & (11 + i)).Value = MELA_MIN(i) * Unite
#         ' Moment maximaux à l'ELA non pondéré
#         Paroi.getCellRangeByName(Paroi.getCellRangeByName("D62").String & (11 + i)).Value = MELA_MAX(i) * Unite
#         ' Moment minimaux à PERSO non pondéré
#         Paroi.getCellRangeByName(Paroi.getCellRangeByName("D55").String & (11 + i)).Value = MPERSO_MIN(i) * Unite
#         ' Moment maximaux à PERSO non pondéré
#         Paroi.getCellRangeByName(Paroi.getCellRangeByName("D56").String & (11 + i)).Value = MPERSO_MAX(i) * Unite
#         End If
#     Next
    
#     ' Efforts dans les butons
#     ii = Paroi.getCellRangeByName("C35").Value
#     jj = Paroi.getCellRangeByName("D35").Value
#     'For i = 0 To (nobuton-1)
#     '    For j = 0 To 100
#     '        If j > nombredesphases Then
#     '        Paroi.getCellByPosition(jj + j - 1, ii + i - 1).Value = ""
#     '        Else
#     '        Paroi.getCellByPosition(jj + j - 1, ii + i - 1).Value = BUTON(j, i) * Unite
#     '        End If
#     '    Next
#     'Next
    
#     ' Déplacement
#     Paroi.getCellRangeByName(Paroi.getCellRangeByName("C21").String).Value = dELU_TETE
#     Paroi.getCellRangeByName(Paroi.getCellRangeByName("D21").String).Value = dELS_TETE
#     Paroi.getCellRangeByName(Paroi.getCellRangeByName("E21").String).Value = dELA_TETE

#     Paroi.getCellRangeByName(Paroi.getCellRangeByName("C22").String).Value = dELU_TRAVEE
#     Paroi.getCellRangeByName(Paroi.getCellRangeByName("D22").String).Value = dELS_TRAVEE
#     Paroi.getCellRangeByName(Paroi.getCellRangeByName("E22").String).Value = dELA_TRAVEE
    
#     'Application.ScreenUpdating = True ' turn on the screen updating
    
#     'Application.Calculate
    
#     'MsgBox "Résultats mis à jour"
	
# 	status1.String = "Reloading sheets"
	
# 	wb.calculateAll()
	
# 	status1.String = "Done"
	
# End Sub