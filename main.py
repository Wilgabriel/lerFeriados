import tkinter as tk
from tkiner import filedialog

def escolher_arquivo():
    root = tk.Tk()
    root.withdraw()
    caminho_arquivo = filedialog.askopenfilename(filetypes=[("Arquivos PDF", "*.pdf")])
    return caminho_arquivo

arquivo_pdf = escolher_arquivo()
print(f"Arquivo selecionado : {arquivo_pdf}")