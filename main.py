import pdflumber
import requests
import re
from datetime import datetime
import tkinter as tk
from tkiner import filedialog
from tkinter import messagebox

def escolher_arquivo(): #INTERFACE
    root = tk.Tk()
    root.withdraw()
    caminho_arquivo = filedialog.askopenfilename(filetypes=[("Arquivos PDF", "*.pdf")])
    return caminho_arquivo

arquivo_pdf = escolher_arquivo()
print(f"Arquivo selecionado : {arquivo_pdf}")

def extrair_datas_pdf(caminho_pdf): #LER PDF
    datas = []
    with pdflumber.open(caminho_pdf) as pdf
        for pagina in pdf.pages:
            texto = pagina.extract_text()
            
    return datas

def verificar_feriados(data,ano):
    url = "https://date.nager.at/api/v3/PublicHolidays/2025/BR"
    resposta = requests.get(url)

    if resposta.status_code == 200:
        feriados = resposta.json()
        for feriado in feriados:
            if feriado["date"] == data_formatada:
                return True
    return False

caminho pdf = "file:///C:/Users/202504159721/AppData/Local/Temp/4/0f6005af-d7d0-4a2e-8304-582227393969_Trabalho.zip.969/Trabalho/Lista%20de%20datas.pdf"
datas_extraidas = extrair_datas_pdf(caminho_pdf)
ano = 2025
feriados = [data for data in datas_extraidas if verificar_feriados(data,ano)]

print("Datas extraidas e que são feriados:", feriados)

def atualizar_interface(feriados):
    root = tk.Tk()
    root.title("Feriados extraidos PDF")

    if feriados:
        texto_feriados = "\n".join(feriados)
    else:
        texto_feriados = "Nenhum foi encontrado"

    label_feriados = tk.Label(root, text="Datas que são feriados:", font=("Helvetica", 12))
    label_feriados.pack(pady=10)

    resultado_feriados = tk.Label(root, text=texto_feriados, font=("Helvetica", 12))
    resultado_feriados.pack(pady=10)

    root.mainloop()
