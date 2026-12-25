# libs
from rich import print
from rich.console import Console
from rich.prompt import Prompt
import time

from  urllib.parse import urlparse, parse_qs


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


def opt1():
    link = Prompt.ask("[bold white]Insira aqui o link da musica:[/bold white] ")

    retorno = validar_url(link)

    if retorno == True:
        print("[bold green]URL válida![/bold green]")
    else: 
        while True:
            print("[bold red]URL inválida!")

            link = Prompt.ask("[bold white]Insira aqui um link válido:[/bold white] ")
            retorno = validar_url(link)

            if retorno == True:
                print("[bold green]URL válida![/bold green]")
                break

    Prompt.ask("Pressione ENTER para voltar ao menu", default="")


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


