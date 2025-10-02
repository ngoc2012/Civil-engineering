# -*- coding: utf-8 -*-

# # from readCsv import readCsvList
# # profiles = readCsvList("C:/Users/mnnguyen/Documents/References/profiles.csv", startLine=2, keyLine=1, delimiter=",")
# # iso-8859-1
# # latin-1
# txt = ""
# with open("C:/Users/mnnguyen/Documents/Gcpm/users/ngoc2012/Gentilly/RIDO/COUPE26T.LST", encoding='latin-1') as f:
#     for line in f:
#         txt += line

# txt = txt.split("")

# txt0 = r"\documentclass[6pt]{article}" + "\n"
# txt0 += r"%\usepackage[landscape,a4paper,bindingoffset=0.1in,%" + "\n"
# txt0 += r"\usepackage[a4paper,bindingoffset=0.1in,%" + "\n"
# txt0 += r"            left=2cm,right=0.1in,top=1.3cm,bottom=1.4cm,%" + "\n"
# txt0 += r"            footskip=.1in]{geometry}" + "\n"
# txt0 += r"\setlength\parindent{0pt}" + "\n"
# txt0 += r"\begin{document}" + "\n"
# txt0 += r"\begin{scriptsize}" + "\n"
# for i, t in enumerate(txt):
#     txt0 += r"\begin{verbatim}" + "\n"
#     # txt0 += bytes(t,'iso-8859-1').decode('utf-8')
#     txt0 += t
#     txt0 += r"\end{verbatim}" + "\n"
#     if i < (len(txt) - 2):
#         txt0 += r"\newpage" + "\n"
# txt0 += r"\end{scriptsize}" + "\n"
# txt0 += r"\end{document}" + "\n"

# with open("C:/Users/mnnguyen/Documents/Gcpm/users/ngoc2012/Gentilly/RIDO/COUPE26T.LST.tex", "w") as f:
#     f.write(txt0)

from PyPDF2 import PdfFileWriter, PdfFileReader

output = PdfFileWriter()
with open("C:/Users/mnnguyen/Documents/Gcpm/users/ngoc2012/Gentilly/RIDO/COUPE2#01.pdf", 'rb') as f:
    input1 = PdfFileReader(f)
    # input1 = PdfFileReader(file("C:/Users/mnnguyen/Documents/Gcpm/users/ngoc2012/Gentilly/RIDO/COUPE2#01.pdf", "rb"))

    # print the title of document1.pdf
    print("title = %s" % (input1.getDocumentInfo().title))

    # add page 1 from input1 to output document, unchanged
    output.addPage(input1.getPage(0))

    # add page 2 from input1, but rotated clockwise 90 degrees
    output.addPage(input1.getPage(1).rotateClockwise(90))

    # add page 3 from input1, rotated the other way:
    output.addPage(input1.getPage(2).rotateCounterClockwise(90))
    # alt: output.addPage(input1.getPage(2).rotateClockwise(270))

    # add page 4 from input1, but first add a watermark from another pdf:
    page4 = input1.getPage(3)
    with open("C:/Users/mnnguyen/Documents/Gcpm/users/ngoc2012/Gentilly/RIDO/COUPE4#01.pdf", 'rb') as f:
        watermark = PdfFileReader(f)
        # watermark = PdfFileReader(file("C:/Users/mnnguyen/Documents/Gcpm/users/ngoc2012/Gentilly/RIDO/COUPE4#01.pdf", "rb"))
        page4.mergePage(watermark.getPage(0))

        # add page 5 from input1, but crop it to half size:
        page5 = input1.getPage(4)
        page5.mediaBox.upperRight = (
            page5.mediaBox.getUpperRight_x() / 2,
            page5.mediaBox.getUpperRight_y() / 2
        )
        output.addPage(page5)

        # print how many pages input1 has:
        print("document1.pdf has %s pages." % input1.getNumPages())

        # finally, write "output" to document-output.pdf
        with open("C:/Users/mnnguyen/Documents/Gcpm/users/ngoc2012/Gentilly/RIDO/COUPE2#01_1.pdf", 'wb') as out:
            output.write(out)
        # outputStream = file("document-output.pdf", "wb")
        # output.write(outputStream)
        # outputStream.close()