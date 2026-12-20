import os, shutil, sys, unicodedata
from contextlib import contextmanager
from datetime import datetime

# Largura de Títulos e Separadores
LARGURA = 60

# Formato único de datas em toda a aplicação (ordenável como texto).
FORMATO_DATA = "%H:%M:%S %d-%m-%Y"

# ------
# DATAS
# ------

# Retorna a data e hora atuala como texto como FORMATO_DATA
def agora():
    return datetime.now().strftime(FORMATO_DATA)

# Esta função avalia se a data cumpre o formato pretendido, pois pode ter sido escrito á mão.
def data_valida(texto):
    try:
        datetime.strptime(texto, FORMATO_DATA)
        return True
    except:
        return False

# Função que remove os acentos e cedilhas - Usado principalmente pela Forca e pelo Wordle
def remover_acentos(texto): 
    resultado = "" 
    for caracter in unicodedata.normalize("NFD", texto): #NFD: Separa os acentos das letras, formando por exemplo "é" = "e´" 
        if unicodedata.category(caracter) != "Mn": #Se o caracter NÃO for um acento solto (Mn), é uma letra (ou hífen), por isso guarda-se. Os acentos soltos são ignorados
            resultado = resultado + caracter
    return resultado