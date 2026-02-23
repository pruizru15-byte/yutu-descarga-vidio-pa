import sys
import time
from colorama import Fore, init

init(autoreset=True)


def escribir_lento(texto, delay=0.004):
    for caracter in texto:
        sys.stdout.write(caracter)
        sys.stdout.flush()
        time.sleep(delay)


def banner():
    arte = f"""
{Fore.RED}
██████╗  ██████╗ ██████╗ ██╗   ██╗
██╔══██╗██╔═══██╗██╔══██╗╚██╗ ██╔╝
██████╔╝██║   ██║██████╔╝ ╚████╔╝ 
██╔═══╝ ██║   ██║██╔═══╝   ╚██╔╝  
██║     ╚██████╔╝██║        ██║   
╚═╝      ╚═════╝ ╚═╝        ╚═╝   

▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
            [  P O . P Y  ]
        YouTube Downloader PRO
▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓
"""

    escribir_lento(arte, 0.0015)
    time.sleep(0.3)
    print(Fore.RED + "\nInicializando sistema...\n")
    time.sleep(0.5)