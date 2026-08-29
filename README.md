🎵 LyricsSync Terminal / Lrcify

🇪🇸 Español
Una herramienta minimalista y potente desarrollada en Python para la terminal que reproduce música en tu cuenta de Spotify mientras muestra las letras sincronizadas en tiempo real con carátula real en alta calidad, control de pausa inteligente y la opción de saltar canciones al instante.


------------------------------------------------------------------------------------------------------------------------------------------------------


🚀 Características Principales
Sincronización en Tiempo Real: Obtiene letras sincronizadas desde LRCLIB sin almacenar archivos temporales en tu disco duro (todo se procesa en memoria RAM).

(!) Carátula Real en la Terminal: Renderiza la carátula oficial del álbum de Spotify directamente en el interior de la terminal de VS Code mediante protocolos de imagen en línea.

(!) Sincronización Inteligente de Pausa: Si pausas la música desde tu celular, el teclado u otro dispositivo, la terminal se congela ordenadamente y se reanuda al despausar sin perder el ritmo.

(!) Salto Rápido: Presionando la tecla - a mitad de la reproducción, la canción actual se detiene de inmediato y la terminal se limpia para que busques otra pista al instante.

(!) Modo Continuo: Al finalizar una canción, el sistema vuelve automáticamente al buscador sin cerrar la aplicación.


------------------------------------------------------------------------------------------------------------------------------------------------------


⚙️ Guía de Instalación desde Cero (VS Code Recién Instalado)
Si tienes Visual Studio Code recién instalado y configurado por defecto, sigue estos pasos al pie de la letra para preparar tu entorno:

1. Instalar Python y Git
Asegúrate de tener instalado Python (versión 3.10 o superior) en tu sistema. Durante la instalación en Windows, marca la casilla "Add Python to PATH" (Añadir Python al PATH).

2. Verifica la instalación abriendo una terminal nueva en VS Code (Ctrl + Shift + ) y escribiendo:

python --version

------------------------------------------------------------------------------------------------------------------------------------------------------


2. Configurar VS Code para ver las Carátulas
Para que la terminal integrada de VS Code permita mostrar las imágenes reales de las carátulas, debes habilitar el soporte gráfico:

1. Abre la configuración de VS Code presionando Ctrl + ,.

2. En la barra de búsqueda superior, escribe: enable images.

3. Busca la opción Terminal > Integrated: Enable Images y marca la casilla (true).


------------------------------------------------------------------------------------------------------------------------------------------------------


3. Instalar Dependencias desde la Terminal

1. Abre la terminal integrada en VS Code (Ctrl + Shift + ~) y ejecuta los siguientes comandos para instalar las librerías necesarias de Python (requests para consultas web y spotipy para la API de Spotify):


pip install requests spotipy


------------------------------------------------------------------------------------------------------------------------------------------------------


4. Configurar tus Credenciales de Spotify
Para que la aplicación pueda controlar tu reproductor, necesitas una cuenta de Spotify (se recomienda Spotify Premium para control remoto de reproducción) y registrar una app gratuita:

1. Entra a Spotify Developer Dashboard.

2. Crea una nueva aplicación.

3. En la configuración de la app, añade la siguiente Redirect URI: [http://127.0.0.1:8080].

4. Copia tu Client ID y Client Secret.

5. Pégalas dentro de tu archivo main.py en las variables correspondientes:

Python
SPOTIFY_CLIENT_ID = "tu_client_id_aqui"
SPOTIFY_CLIENT_SECRET = "tu_client_secret_aqui"
SPOTIFY_REDIRECT_URI = "http://127.0.0.1:8080"


------------------------------------------------------------------------------------------------------------------------------------------------------


💻 Uso

Asegúrate de tener Spotify abierto en tu PC, teléfono o dispositivo activo.

1. Ejecuta el script desde la terminal de VS Code:

2. python main.py

3. Escribe el nombre de la canción y/o artista que deseas buscar.

4. Selecciona el número de la canción en la lista y disfruta de la música con su carátula y letra sincronizada.

Controles útiles:

(!) Presiona la tecla - en cualquier momento para interrumpir la canción y buscar otra.

(!) Escribe q o presiona Ctrl + C para salir de la aplicación.


------------------------------------------------------------------------------------------------------------------------------------------------------


🤝 Modificaciones y Contribuciones

Este proyecto es completamente abierto y flexible. ¡Siéntete totalmente libre de modificarlo, adaptarlo a tus gustos, agregarle nuevos efectos visuales, cambiar los colores ANSI o integrarle nuevas funciones! Las propuestas y mejoras son siempre bienvenidas.