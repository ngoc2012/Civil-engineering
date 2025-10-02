
def path_leaf(path):
	# Get filename from path
	import ntpath
	ntpath.basename("a/b/c")
	head, tail = ntpath.split(path)
	return tail or ntpath.basename(head)

def getDir(filename):
	fn = path_leaf(filename)
	dir = filename.split(fn)
	return dir[0]

def getFullFileName(filename):
	fn = path_leaf(filename)
	fn1 = fn.split(".")
	dir = filename.split(fn)
	return(dir[0] + fn1[0])

def getFileName(filename):
	fn = path_leaf(filename)
	fn1 = fn.split(".")
	return '.'.join(fn1[:len(fn1)-1])