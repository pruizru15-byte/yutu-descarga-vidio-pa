import yt_dlp
import sys
from pathlib import Path
from colorama import Fore, init
from banner import banner
init(autoreset=True)


# =========================
# BANNER
# =========================


# =========================
# RUTA DE DESCARGA
# =========================
def obtener_ruta_descarga(ruta_usuario=None):
    if ruta_usuario:
        ruta_base = Path(ruta_usuario).expanduser()
    else:
        ruta_base = Path.home() / "Downloads"

    ruta_final = ruta_base / "PO.PY"

    try:
        ruta_final.mkdir(parents=True, exist_ok=True)
        return ruta_final
    except Exception as e:
        print(Fore.RED + f"Error creando carpeta: {e}")
        sys.exit()


# =========================
# DESCARGA
# =========================
import yt_dlp
import sys

def descargar(url, opcion, ruta_destino):

    import sys

    def barra_progreso(d):
       if d['status'] == 'downloading':
           porcentaje_num = d.get('_percent', 0.0)

           largo_barra = 40
           llenado = int(largo_barra * porcentaje_num / 100)
           barra = "█" * llenado + "-" * (largo_barra - llenado)

           sys.stdout.write(
            f"\rDescargando... [{barra}] {porcentaje_num:5.1f}%"
        )
           sys.stdout.flush()

       elif d['status'] == 'finished':
        print("\nProcesando archivo...")
    opciones = {
        "1": {
              'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/mp4',
               'merge_output_format': 'mp4',
               'noplaylist': True
        },
        "2": {
            'format': 'bestvideo[height<=720]+bestaudio/best[height<=720]',
            'merge_output_format': 'mp4',
            'noplaylist': True
        },
        "3": {
            'format': 'bestaudio/best',
            'noplaylist': True,
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }]
        },
        "4": {
            'format': 'bestvideo+bestaudio/best',
            'merge_output_format': 'mp4',
            'noplaylist': False
        }
    }
    ydl_opts = {
    'outtmpl': str(ruta_destino / '%(title)s.%(ext)s'),
    'quiet': True,
    'no_warnings': True,
    'progress_hooks': [barra_progreso],
    'nocolor': True,

    'ffmpeg_location': r'C:\ffmpeg\bin',  # 🔥 CLAVE

    'retries': 10,
    'fragment_retries': 10,
    'socket_timeout': 30,

    **opciones.get(opcion, {})
}


    try:
        print("\nIniciando descarga...\n")

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])

        print("\n✔ Descarga completada.\n")

    except Exception as e:
        print(f"\n✖ Error: {e}\n")

# =========================
# MENU
# =========================
def menu():
    print(Fore.WHITE + """
[1] Mejor calidad (MP4)
[2] 720p
[3] Solo audio MP3
[4] Playlist completa
[0] Salir
""")


# =========================
# MAIN
# =========================
def main():
    banner()

    while True:
        menu()
        opcion = input(Fore.BLUE + "Selecciona una opción: ")

        if opcion == "0":
            print(Fore.MAGENTA + "Saliendo...")
            sys.exit()

        url = input(Fore.BLUE + "Pega la URL: ")

        print("\nRuta personalizada? (ENTER = Descargas por defecto)")
        ruta_usuario = input("Ruta: ").strip()

        ruta_destino = obtener_ruta_descarga(ruta_usuario if ruta_usuario else None)

        descargar(url, opcion, ruta_destino)


if __name__ == "__main__":
    main()