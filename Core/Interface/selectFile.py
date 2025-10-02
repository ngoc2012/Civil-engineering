# -*- coding: utf-8 -*-

from Tkinter import *
import Tkinter, Tkconstants, tkFileDialog
import tkMessageBox

# Get filename from path
def path_leaf(self, path):
	import ntpath
	ntpath.basename("a/b/c")
	head, tail = ntpath.split(path)
	return tail or ntpath.basename(head)	

def dialog(self):
	root = Tk()
	# python 3 root.filename =  filedialog.askopenfilename(initialdir = "C://Users//mnnguyen//OneDrive//Luclak//FreeCAD",title = "Select file",filetypes = (("dxf files","*.dxf"),("all files","*.*")))
	self.filename =  tkFileDialog.askopenfilename(initialdir = "C://Users//mnnguyen//OneDrive//Luclak//FreeCAD",title = "Select file",filetypes = (("dxf files","*.dxf"),("all files","*.*")))
    #root.mainloop()
	#root.destroy()