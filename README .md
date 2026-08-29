🎵 LyricsSync Terminal / Lrcify

🇬🇧 English
A minimalist and powerful terminal-based tool built in Python that plays music on your Spotify account while displaying synchronized lyrics in real-time featuring real high-quality album art, smart pause control, and instant song-skipping capabilities.


------------------------------------------------------------------------------------------------------------------------------------------------------


🚀 Key Features
Real-Time Synchronization: Fetches synced lyrics from LRCLIB without saving temporary files to your hard drive (everything is processed directly in RAM).

(!) Real Album Art in the Terminal: Renders the official Spotify album cover directly inside the VS Code terminal using inline image protocols.

(!) Smart Pause Sync: If you pause the music from your phone, keyboard, or any external device, the terminal cleanly pauses and resumes seamlessly without losing sync.

(!) Quick Skip: Pressing the - key mid-playback immediately stops the current track and clears the terminal so you can search for a new song instantly.

(!) Continuous Mode: Once a song ends, the system automatically loops back to the search prompt without closing the application.


------------------------------------------------------------------------------------------------------------------------------------------------------


⚙️ Fresh Installation Guide (Freshly Installed VS Code)
If you have Visual Studio Code freshly installed with default settings, follow these step-by-step instructions to set up your environment:

1. Install Python and Git
Make sure you have Python (version 3.10 or higher) installed on your system. During installation on Windows, check the option "Add Python to PATH".

2. Verify the installation by opening a new terminal in VS Code (Ctrl + Shift + `) and typing:

python --version


------------------------------------------------------------------------------------------------------------------------------------------------------


2. Configure VS Code for Album Art Support
To allow VS Code's integrated terminal to display real album images, enable graphic rendering support:

1. Open VS Code settings by pressing Ctrl + ,.

2. In the top search bar, type: enable images.

3. Locate Terminal > Integrated: Enable Images and check the box (true).


------------------------------------------------------------------------------------------------------------------------------------------------------


3. Install Dependencies via Terminal

1. Open your integrated terminal in VS Code (Ctrl + Shift + ~) and run the following commands to install the required Python libraries (requests for web fetching and spotipy for the Spotify API):

pip install requests spotipy


------------------------------------------------------------------------------------------------------------------------------------------------------


4. Set Up Your Spotify Credentials
To let the app control your player, you need a Spotify account (preferably Spotify Premium for playback control) and a registered developer app:

1. Go to the Spotify Developer Dashboard.

2. Create a new application.

3. In your app settings, add the following Redirect URI: [http://127.0.0.1:8080].

4. Copy your Client ID and Client Secret.

5. Paste them into your main.py file under the corresponding variables:

Python
SPOTIFY_CLIENT_ID = "your_client_id_here"
SPOTIFY_CLIENT_SECRET = "your_client_secret_here"
SPOTIFY_REDIRECT_URI = "http://127.0.0.1:8080"


------------------------------------------------------------------------------------------------------------------------------------------------------


💻 Usage

Make sure Spotify is open and active on your PC, phone, or connected device.

1. Run the script from your VS Code terminal:

2. python main.py

3. Type the name of the song and/or artist you want to search for.

4. Select the matching number from the list and enjoy the music along with its album art and synced lyrics.

Helpful Controls:

(!) Press the - key at any time to interrupt the song and search for another.

(!) Type q or press Ctrl + C to exit the application.


------------------------------------------------------------------------------------------------------------------------------------------------------


🤝 Modifications and Contributions

This project is completely open and flexible. Feel free to modify it, adapt it to your taste, add new visual effects, change the ANSI colors, or integrate new features! Proposals and improvements are always welcome.