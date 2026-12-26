# libs
from rich import print
from rich.console import Console
from rich.prompt import Prompt
import time

from  urllib.parse import urlparse, parse_qs

caracteres_proibidos = ['\\', '/', ':', '*', '?', '"', '<', '>', '|']   # // -> /
console = Console()

#functions
def inicializacao():
    print("[italic red]Sonneto YT Downloader[/italic red]")

    with console.status("Inicializando", spinner="dots"):
        time.sleep(3)
    console.print("[bold green]Sonneto inicializado com sucesso!")


def encerramento():

    with console.status("[bold red]Encerrando o programa", spinner="dots"):
        time.sleep(3)
    console.print("[bold green]Sonneto encerrado com sucesso. Até mais!")


def linhas():
    print("--------------------------------------------")


def validar_url(url):
    try:
        resultado = urlparse(url)
    except ValueError:
        return False
    
    parametros = parse_qs(resultado.query)

    if (resultado.scheme == "https") and \
        (resultado.netloc == "www.youtube.com" or resultado.netloc == "youtube.com") and \
        (resultado.path == "/watch") and \
        ("v" in parametros and parametros["v"][0] != ""):
            return True

    elif (resultado.scheme == "https") and \
        (resultado.netloc == "youtu.be") and \
        (resultado.path[1:] != "") and \
        ("/" not in resultado.path[1:]):
            return True
    else:
        return False


def verificar_vazio(nome_mp3):
    if nome_mp3 == "":
        return True
    else:
        return False
    
def verificar_caractere(nome_mp3, caracteres_proibidos):
    for c in caracteres_proibidos:
        if c in nome_mp3:
            return True
        
    return False

def validar_nome_arquivo(nome_mp3):
    if (verificar_vazio(nome_mp3) == True):
        return False
    
    if (verificar_caractere(nome_mp3, caracteres_proibidos) == True):
        return False
    
    return True         # nome válido


def opt1():
    linhas()

    link = Prompt.ask("[bold white]Insira aqui o link da musica[/bold white] ")
    retorno = validar_url(link)

    while True:
        if retorno == True:
            print("[bold green]url valida[/bold green]")
            linhas()
            break
        else:
            print("[bold red]url invalida[/bold red]")
            link = Prompt.ask("[bold white]Insira aqui um link válido[/bold white] ")
            retorno = validar_url(link)

    nome_mp3 = Prompt.ask("[italic blue]Insira o nome que será dado ao arquivo[/italic blue]").strip()
    retorno = validar_nome_arquivo(nome_mp3)

    while True:
        if (retorno == True):
            print("[bold green]Nome válido![/bold green]")
            linhas()
            break
        else:
            print("[bold red]Nome invalido[/bold red]")
            nome_mp3 = Prompt.ask("[italic blue]Insira o nome que será dado ao arquivo: [/italic blue]").strip()
            retorno = validar_nome_arquivo(nome_mp3)


    Prompt.ask("[italic white]Pressione ENTER para voltar ao menu[/italic white]", default="")


def menu():

    while True:
        print("[bold white] 1 - Baixar nova música [/bold white]")
        print("[bold white] 0 - Sair [/bold white]")

        while True:
            try:
                choice = int(Prompt.ask("[bold white]Digite sua escolha aqui[/bold white]"))
                if choice in (0, 1):
                    break 
                else:
                    choice = int(Prompt.ask("[italic red]Digite uma opção válida[/italic red]"))
            except ValueError:
                print("Valor inválido!Digite apenas números!\n")


        if choice == 1:
            opt1()

        if choice == 0:
            encerramento()
            break

inicializacao()
menu()


