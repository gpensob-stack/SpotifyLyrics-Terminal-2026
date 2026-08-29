"""
Lyrics by GeKko_2026 - Versión completa con reproducción en Spotify y carátula real.

"""

import os
import re
import sys
import time
import base64
import msvcrt
import requests
import spotipy
from spotipy.oauth2 import SpotifyOAuth

# --- CONFIGURACIÓN ---
LRCLIB_SEARCH_URL = "https://lrclib.net/api/search"

# --- TUS CREDENCIALES DE SPOTIFY ---
SPOTIFY_CLIENT_ID = "TU_CLIENT_ID_AQUI"
SPOTIFY_CLIENT_SECRET = "TU_CLIENT_SECRET_AQUI"
SPOTIFY_REDIRECT_URI = "http://127.0.0.1:8080"

# ANSI colors
YELLOW = '\033[93m'
CYAN = '\033[96m'
GREEN = '\033[92m'
DIM = '\033[2m'
RESET = '\033[0m'

def search_songs(query: str) -> list:
    response = requests.get(
        LRCLIB_SEARCH_URL,
        params={"q": query},
        headers={"User-Agent": "LyricsByGeKko_2026/1.0"},
        timeout=15,
    )
    response.raise_for_status()
    return response.json()

def dedupe_results(results: list) -> list:
    seen = {}
    order = []
    for r in results:
        key = (r.get("trackName", ""), r.get("artistName", ""))
        if key not in seen:
            seen[key] = r
            order.append(key)
        elif not seen[key].get("syncedLyrics") and r.get("syncedLyrics"):
            seen[key] = r
    return [seen[key] for key in order]

def choose_result(results: list) -> dict:
    print(f"\n{CYAN}Se encontraron {len(results)} resultados:{RESET}\n")
    for i, r in enumerate(results, start=1):
        track = r.get("trackName", "?")
        artist = r.get("artistName", "?")
        print(f"  {GREEN}{i:>2}.{RESET} {track} — {artist}")
        time.sleep(0.15)

    while True:
        choice = input(f"\n{CYAN}Elige un número (o 'q' para salir): {RESET}").strip()
        if choice.lower() == "q":
            sys.exit(0)
        if choice.isdigit() and 1 <= int(choice) <= len(results):
            return results[int(choice) - 1]
        print("\u2A09 Opción inválida, intenta de nuevo.")

def parse_lyrics_from_text(lrc_content: str) -> list:
    pattern = re.compile(r"\[(\d+):(\d+\.\d+)\](.*)")
    lyrics = []
    for line in lrc_content.splitlines():
        match = pattern.match(line.strip())
        if match:
            minutes, seconds, text = match.groups()
            lyrics.append((int(minutes) * 60 + float(seconds), text.strip()))
    return lyrics

def print_literal_album_art(image_url):
    """Descarga la carátula de Spotify y la imprime de forma literal en la terminal."""
    if not image_url:
        return
    try:
        response = requests.get(image_url, timeout=5)
        img_bytes = response.content
        encoded = base64.b64encode(img_bytes).decode('ascii')
        sys.stdout.write(f"\n\033]1337;File=inline=1:{encoded}\a\n")
        sys.stdout.flush()
    except Exception:
        pass

def play_on_spotify(track_name, artist_name):
    """Autentica, busca la canción, muestra la carátula real y le da Play."""
    try:
        sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
            client_id=SPOTIFY_CLIENT_ID,
            client_secret=SPOTIFY_CLIENT_SECRET,
            redirect_uri=SPOTIFY_REDIRECT_URI,
            scope="user-modify-playback-state user-read-playback-state"
        ))
        
        query = f"track:{track_name} artist:{artist_name}"
        result = sp.search(q=query, type="track", limit=1)
        
        if result['tracks']['items']:
            track_item = result['tracks']['items'][0]
            track_uri = track_item['uri']
            
            images = track_item.get('album', {}).get('images', [])
            image_url = images[1]['url'] if len(images) > 1 else (images[0]['url'] if images else None)
            
            sys.stdout.write("\033[H\033[J")
            sys.stdout.flush()
            
            if image_url:
                print_literal_album_art(image_url)
                
            sp.start_playback(uris=[track_uri])
            print(f"{GREEN}▶ Iniciando reproducción en Spotify...{RESET}")
            return sp
        else:
            print(f"{DIM}No se encontró la canción en Spotify.{RESET}")
            return None
    except spotipy.exceptions.SpotifyException:
        print(f"\n{YELLOW}⚠️  Aviso: Asegúrate de tener Spotify abierto y activo.{RESET}")
        return None

def play_lyrics_smart(sp, lyrics):
    """Reproduce la letra y permite saltar presionando '-'."""
    if not lyrics:
        print("⚠️  Este contenido no tiene timestamps sincronizados.")
        return False

    current_line_idx = 0
    total_lines = len(lyrics)
    is_paused_printed = False

    print(f"\n{GREEN}▶ Reproduciendo... [Presiona '-' para cambiar de canción]{RESET}\n")

    while current_line_idx < total_lines:
        try:
            if msvcrt.kbhit():
                key = msvcrt.getch()
                if key == b'-':
                    try:
                        sp.pause_playback()
                    except Exception:
                        pass
                    return True # Señal de que se presionó '-' para saltar

            playback = sp.current_playback()

            if not playback or not playback.get('is_playing'):
                if not is_paused_printed:
                    sys.stdout.write(f"\r{DIM}⏸️  Música pausada... [Presiona '-' para cambiar]{RESET}          ")
                    sys.stdout.flush()
                    is_paused_printed = True
                
                if msvcrt.kbhit() and msvcrt.getch() == b'-':
                    return True

                time.sleep(0.5)
                continue

            if is_paused_printed:
                sys.stdout.write('\r' + ' ' * 90 + '\r')
                is_paused_printed = False

            progress_ms = playback.get('progress_ms', 0)
            current_time = progress_ms / 1000.0

            target_ts, text = lyrics[current_line_idx]

            if current_time >= target_ts:
                sys.stdout.write('\r' + ' ' * 80 + '\r')
                
                for char in text:
                    sys.stdout.write(YELLOW + char)
                    sys.stdout.flush()
                    time.sleep(0.015)
                
                sys.stdout.write(RESET + '\n')
                sys.stdout.flush()
                current_line_idx += 1
            else:
                time.sleep(0.1)

        except KeyboardInterrupt:
            print(f"\n{RESET}Reproducción detenida por el usuario.")
            sys.exit(0)
        except Exception:
            time.sleep(1)

    return False

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stdin.reconfigure(encoding='utf-8')

    while True:
        try:
            # Limpiamos la terminal al inicio de cada ciclo para borrar todo lo anterior
            sys.stdout.write("\033[H\033[J")
            sys.stdout.flush()

            query = input(f"{CYAN}🔍 Busca una canción (nombre y/o artista) [o 'q' para salir]: {RESET}").strip()
            if not query:
                continue
            if query.lower() == 'q':
                print(f"{GREEN}¡Hasta luego!{RESET}")
                sys.exit(0)

            results = search_songs(query)
            if not results:
                print(f"{YELLOW}⚠️  No se encontraron resultados. Intenta con otra búsqueda.{RESET}")
                time.sleep(1.5)
                continue

            results = dedupe_results(results)
            selected = choose_result(results)
            
            lrc_content = selected.get("syncedLyrics") or selected.get("plainLyrics")
            if not lrc_content:
                print(f"{YELLOW}⚠️  No hay letra disponible para esta canción.{RESET}")
                time.sleep(1.5)
                continue
                
            lyrics = parse_lyrics_from_text(lrc_content)

            sp = play_on_spotify(selected.get("trackName"), selected.get("artistName"))
            
            if sp:
                time.sleep(1)
                skipped = play_lyrics_smart(sp, lyrics)
                if skipped:
                    continue # Vuelve arriba limpiando la pantalla de inmediato
                
            print(f"\n{GREEN}🏁 Fin de la canción. Presiona Enter para continuar...{RESET}")
            input()
            
        except (KeyboardInterrupt, EOFError):
            print(f"\n{GREEN}¡Hasta luego!{RESET}")
            sys.exit(0)