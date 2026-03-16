from fpdf import FPDF

pdf = FPDF()

pdf.add_page()

pdf.set_font('Arial', size = 40, style = 'B')
pdf.set_text_color(0,0,255)
pdf.cell(w=0,h=40,txt='Bolletta',border=1,align='C',ln=1) #questo metodo lavora per celle!
#border = 1 mette il bordo; ln = 1 permette alla nuova cella di esere creata sotto la esistente;

pdf.set_font('Arial', size = 22, style = 'B')
pdf.set_text_color(0,0,0)
pdf.cell(w=50,h=20,txt='Periodo:',border=0,align='L')

pdf.set_font('Arial', size = 22, style = 'B')
pdf.set_text_color(0,0,0)
pdf.cell(w=50,h=20,txt='Marzo',border=0,align='L',ln=1)

pdf.set_font('Arial', size = 22, style = 'B')
pdf.set_text_color(0,0,0)
pdf.cell(w=50,h=20,txt='Anna',border=0,align='L')

pdf.set_font('Arial', size = 22, style = 'B')
pdf.set_text_color(0,0,0)
pdf.cell(w=50,h=20,txt='100',border=0,align='L',ln=1)

pdf.set_font('Arial', size = 22, style = 'B')
pdf.set_text_color(0,0,0)
pdf.cell(w=50,h=20,txt='Mario',border=0,align='L')

pdf.set_font('Arial', size = 22, style = 'B')
pdf.set_text_color(0,0,0)
pdf.cell(w=50,h=20,txt='140',border=0,align='L',ln=1)


pdf.output('prova.pdf')