# -*- coding: utf-8 -*-

def pdf2img(listDoc):
    
    # Get pdf size
    from PyPDF2 import PdfFileReader
    from wand.image import Image as wi

    for param in listDoc:
        if param['execute']:
            
            txt = param['type'].split("2")
            fileType = txt[1]
            if (fileType == "jpg"):
                fileType0 = "jpeg"
            else:
                fileType0 = fileType
            from Core.Dict.getList import getList
            pageList = getList([param], "page")

            pdf2imgCrop({
                'folder': param['folder'],
                'filename': param['filename'],
                'filePdf': filePdf,
                'fileType': fileType0,
                'pageList': pageList,
                'resolution': param['resolution'],
                'crop': param['crop'],
                'rotate': param['rotate'],
            })

def pdf2imgCrop(param):
    filePdf = param['folder'] + "/" + param['filename'] + ".pdf"

    input1 = PdfFileReader(open(filePdf, 'rb'))
    # Generally, lengths are given as points: 1 pt. = 1/72 in (1in = 2.54 cm)
    size = input1.getPage(0).mediaBox
    sizeCm = [round(float(size[2])/72*2.54, 1), round(float(size[3])/72*2.54, 1)]
    
    pdf = wi(filename=filePdf, resolution=param['resolution'])

    pdfimage = pdf.convert(param['fileType'])
    page_num = 1

    for i, img in enumerate(pdfimage.sequence):
        if ((i+1)in param['pageList']):
            page = wi(image=img)
            proportion = page.size[0]/sizeCm[0]
            # % trim=left botm right top.
            # \includegraphics[page=1, clip, trim=2.0cm 5.0cm 21.0cm 5.0cm
            if param['crop']:
                # left, top, right, bottom
                # page.crop(10, 20, 50, 100)
                page.crop(int(param['crop'][0]*proportion), int(param['crop'][3]*proportion), 
                page.size[0] - int(param['crop'][2]*proportion), page.size[1] - int(param['crop'][1]*proportion))
            if param['rotate']:
                page.rotate(param['rotate'])
            fileImg = param['folder'] + "/" + param['filename'] + "_p" + str(i+1) + "." + fileType
            page.save(filename=fileImg)