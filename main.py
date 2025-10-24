import requests
import PyPDF2
import tkinter
import re

def ObterFeriadosAno(year):
    url = "https://date.nager.at/api/v3/PublicHolidays/" + year + "/BR"

    payload = {}
    headers = {
        'accept': 'application/json',
        'X-CSRF-TOKEN': 'pYBqfz7tfH5NFeqA2YXNhdZIsqRCMmef6FjOTNJz'
    }

    response = requests.request("GET", url, headers=headers, data=payload)
    holidays = re.findall(r'(?<="date":")(\d{4}-\d{2}-\d{2})*', response.text)
    return holidays

def ObterTextoPdf(pdf):
    reader = PyPDF2.PdfReader(pdf)
    return reader.pages[0].extract_text()

def ObterDatasString(text):
    anos = set(re.findall(r'\d{4}', text))
    feriados = []
    for ano in anos:
        feriados += ObterFeriadosAno(ano)

    encontrados = []
    datas = re.findall(r'\d{4}-\d{2}-\d{2}', text)
    for data in datas:
        if data in feriados:
            encontrados.append(data)

    print(encontrados)
    return encontrados

def main():
    root = tkinter.Tk()
    root.title("Verificador de datas")
    root.resizable(False, False)

    filename = tkinter.Entry(root)
    filename.pack()


    button = tkinter.Button(root, command=lambda:ObterDatasString(ObterTextoPdf(filename.get())), text="Verificar")
    button.pack()

    root.mainloop()

main()