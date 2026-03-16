from fpdf import FPDF


class Bill:
    def __init__(self, valore_totale, periodo):
        self.valore_totale = valore_totale
        self.periodo = periodo

class Inquilino:
    def __init__(self, nome, giorni):
        self.nome = nome
        self.giorni = giorni
        
    def paga(self, bill, inquilino2):
        peso = self.giorni / (self.giorni + inquilino2.giorni)
        return bill.valore_totale * peso

class PdfReport:
    def __init__(self, filename):
        self.filename = filename
    
    def crea(self, bill, inqui1, inqui2):
        pdf = FPDF()

        pdf.add_page()
        pdf.set_font('Arial',size = 40, style = 'B')
        pdf.set_text_color(0,0,255)
        pdf.cell(w=0,h=40,txt=f'Bolletta {periodo}',border=1,align='C',ln=1)

        pdf.set_font('Arial', size = 22, style = 'B')
        pdf.set_text_color(0,0,0)
        pdf.cell(w=50,h=20,txt='Periodo:',border=0,align='L')

        pdf.set_font('Arial', size = 22, style = 'B')
        pdf.set_text_color(0,0,0)
        pdf.cell(w=50,h=20,txt=bill.periodo,border=0,align='L',ln=1)
        pdf.cell(w=50,h=20,txt=inqui1.nome,border=0,align='L')
        pdf.cell(w=50,h=20,txt=str(inqui1.paga(bill,inqui2)),border=0,align='L',ln=1)
        pdf.cell(w=50,h=20,txt=inqui2.nome,border=0,align='L')
        pdf.cell(w=50,h=20,txt=str(inqui2.paga(bill,inqui1)),border=0,align='L',ln=1)


        output = self.filename + '.pdf'
        pdf.output(output)


#chiedere all'utente i dati 

prezzo_bolletta = float(input('Inserisci il valore totale della bolletta:'))
periodo = input('A quale periodo si riferisce?')

nome1 = input('Nome primo inquilino:')
giorni1 = float(input(f'Quanti giorni è stato {nome1} in casa?'))

nome2 = input('Nome secondo inquilino:')
giorni2 = float(input(f'Quanti giorni è stato {nome2} in casa?'))


bill = Bill(prezzo_bolletta, periodo)
inqui1 = Inquilino(nome1, giorni1)
inqui2 = Inquilino(nome2, giorni2)

print(f'{nome1} deve pagare: {inqui1.paga(bill,inqui2):.2f} euro')
print(f'{nome2} deve pagare: {inqui2.paga(bill,inqui1):.2f} euro')
print(f'è stato creato un report in pdf relativo al periodo {periodo}.')

nome_file = f'Bolletta {periodo}'
pdf = PdfReport(nome_file)
pdf.crea(bill,inqui1,inqui2)