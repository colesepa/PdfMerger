import os
from pypdf import PdfWriter

pasta = r"D:\1-MARGINAL km 263+100 (NORTE) - FASE 01"
merger = PdfWriter()

arquivos = sorted([
    f for f in os.listdir(pasta) if f.endswith(".pdf")
])

for arquivo in arquivos:
    merger.append(os.path.join(pasta, arquivo))

merger.write("resultado.pdf")
merger.close()