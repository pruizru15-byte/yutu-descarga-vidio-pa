# yutu.py

## Que hace
Script para descargar videos o audio desde YouTube con `yt-dlp`.
Permite elegir entre:
- Mejor calidad (MP4)
- 720p
- Solo audio (MP3)
- Playlist completa

Guarda los archivos en una carpeta llamada `PO.PY` dentro de la ruta indicada (o en `Descargas` si no eliges ruta).

## Requisitos
- Python 3.8+ instalado
- `yt-dlp`
- `colorama`
- FFmpeg instalado (se usa la ruta fija `C:\ffmpeg\bin`)
- El archivo `banner.py` debe estar en la misma carpeta (provee `banner()`)

## Instalacion
En la carpeta del proyecto:

```
python -m pip install yt-dlp colorama
```

### FFmpeg
1. Descarga FFmpeg para Windows.
2. Descomprime y deja la carpeta en `C:\ffmpeg`.
3. Verifica que exista `C:\ffmpeg\bin\ffmpeg.exe`.

> Si FFmpeg esta en otra ruta, edita `ffmpeg_location` en `yutu.py`.

## Como ejecutar
Desde la carpeta `miniproyectos`:

```
python yutu.py
```

## Uso
1. Elige una opcion del menu.
2. Pega la URL del video o playlist.
3. (Opcional) Escribe una ruta de descarga. Si presionas ENTER, se usa `Descargas`.
4. Espera a que termine la descarga.

## Notas
- Para playlist, usa la opcion `[4]`.
- El script crea automaticamente la carpeta `PO.PY` en la ruta elegida.
