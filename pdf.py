# -*- coding: utf-8 -*-

import os
from PyPDF2 import PdfFileReader, PdfFileWriter


fileName3 = "C:\\Users\\mnnguyen\\Documents\\Gcpm\\users\\ngoc2012\\Gentilly\\Notes\\DOE\\En cours\\6°G-EXE-PRO-1-TZ-NDC-0002-0-Butons.pdf"
s1 = fileName3.split("\\")[-1].split(".")[0].split("-")
s1[1] = "DOE"
if s1[7] == "0":
    s1[7] = "A"
else:
    s1[7] = chr(ord(s1[7])+1)

cartouche = "C:\\Users\\mnnguyen\\Documents\\Gcpm\\users\\ngoc2012\\Gentilly\\Notes\\DOE\\En cours\\" + '-'.join(s1) + "_cartouche.pdf"
fileName0 = "C:\\Users\\mnnguyen\\Documents\\Gcpm\\users\\ngoc2012\\Gentilly\\Notes\\DOE\\En cours\\" + '-'.join(s1) + ".pdf"
print(cartouche)
print(fileName0)

pdf = PdfFileReader(fileName3, "rb")
page_count3 = pdf.getNumPages()
pdf2 = PdfFileReader(cartouche, "rb")
pdf_writer = PdfFileWriter()

for page in range(2):
    pdf_writer.addPage(pdf2.getPage(page))

for page in range(2, page_count3, 1):
    pdf_writer.addPage(pdf.getPage(page))

with open(fileName0, 'wb') as out:
    pdf_writer.write(out)

print("File " + fileName0 + " created")

from PyPDF2 import PdfFileWriter, PdfFileReader
import io
from reportlab.pdfgen.canvas import Canvas

#   Left	Bottom	Right	Top
#4	19.98	28.8	0.7	    0.56
# 595.276 841.89
#4	14.8	28.8	0.7	0.49
xcoor = 14.8/21.0*595.276-6 #To be changed according to your pdf
ycoor = 28.8/29.7*841.89+1 #To be changed according to your pdf

input_pdf = PdfFileReader(open(fileName0, "rb"))
fileName = '-'.join(fileName0.split("\\")[-1].split(".")[0].split("-")[:-1])
fileName1 = fileName0.split("\\")[-1].split(".")[0]

page_count = input_pdf.getNumPages()

page_to_merge = range(3, page_count, 1) #Refers to the First page of PDF 

output = PdfFileWriter()

for PAGE in range(page_count):
    if PAGE in page_to_merge:
        inputpdf_page_to_be_merged = input_pdf.getPage(PAGE)

        #print(inputpdf_page_to_be_merged.mediaBox.getWidth(),inputpdf_page_to_be_merged.mediaBox.getHeight())

        packet = io.BytesIO()
        c = Canvas(packet,pagesize=(inputpdf_page_to_be_merged.mediaBox.getWidth(),inputpdf_page_to_be_merged.mediaBox.getHeight()))
        c.setFont('Times-Roman', 11)
        c.setFillColor("white")
        c.setStrokeColor("white")
        c.rect(xcoor,ycoor, (21-19.98-0.7)*595.276, (29.7-28.8-0.49)*841.89, fill=True)
        c.setFillColor("black")
        c.drawString(xcoor,ycoor,fileName)
        c.save()
        packet.seek(0)

        overlay_pdf = PdfFileReader(packet)
        overlay = overlay_pdf.getPage(0)

        inputpdf_page_to_be_merged.mergeRotatedTranslatedPage(overlay, 
                inputpdf_page_to_be_merged.get('/Rotate') or 0, 
                overlay.mediaBox.getWidth()/2, overlay.mediaBox.getWidth()/2)
        output.addPage(inputpdf_page_to_be_merged)
    
    else:
        Page_in_pdf = input_pdf.getPage(PAGE)
        output.addPage(Page_in_pdf)

outputStream = open("C:\\Users\\mnnguyen\\Documents\\Gcpm\\users\\ngoc2012\\Gentilly\\Notes\\DOE\\" + fileName1 + ".pdf", "wb")
output.write(outputStream)
outputStream.close()
