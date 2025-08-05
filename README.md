# Discord Music Bot 🎵

A feature-rich Discord music bot built with Python using discord.py and yt-dlp for high-quality music streaming from YouTube.

## Features

- 🎵 **High-quality audio streaming** from YouTube
- 📋 **Queue management** with add, remove, and shuffle functionality
- ⏯️ **Playback controls** - play, pause, resume, skip, stop
- 🔊 **Volume control** (0-100%)
- 🎨 **Beautiful embeds** with song thumbnails and information
- 🔍 **YouTube search** - just type song names or paste URLs
- 🎮 **Auto-join** voice channels when playing music
- 📊 **Queue display** with current song and upcoming tracks

## Commands

| Command | Description |
|---------|-------------|
| `!join` | Join a voice channel |
| `!play <song>` | Play a song from YouTube (search or URL) |
| `!pause` | Pause the current song |
| `!resume` | Resume the current song |
| `!stop` | Stop playing and clear the queue |
| `!skip` | Skip the current song |
| `!queue` | Show the current queue |
| `!leave` | Leave the voice channel |
| `!volume <0-100>` | Set the volume |
| `!clear` | Clear the queue |
| `!shuffle` | Shuffle the queue |
| `!musichelp` | Show all available commands |

## Setup Instructions

### Prerequisites

1. **Python 3.8+** installed on your system
2. **FFmpeg** installed and added to your system PATH
3. **Discord Bot Token** from the Discord Developer Portal

### Installation

1. **Clone or download this repository**
   ```bash
   git clone <repository-url>
   cd discord-music-bot
   ```

2. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Install FFmpeg**
   - **Windows**: Download from [FFmpeg website](https://ffmpeg.org/download.html) and add to PATH
   - **macOS**: `brew install ffmpeg`
   - **Linux**: `sudo apt install ffmpeg` (Ubuntu/Debian) or `sudo yum install ffmpeg` (CentOS/RHEL)

4. **Create a Discord Bot**
   - Go to [Discord Developer Portal](https://discord.com/developers/applications)
   - Click "New Application" and give it a name
   - Go to the "Bot" section and click "Add Bot"
   - Copy the bot token (you'll need this later)
   - Enable the following bot permissions:
     - Send Messages
     - Use Slash Commands
     - Connect
     - Speak
     - Use Voice Activity

5. **Invite the bot to your server**
   - Go to the "OAuth2" → "URL Generator" section
   - Select "bot" under scopes
   - Select the permissions mentioned above
   - Copy the generated URL and open it in a browser to invite the bot

6. **Configure environment variables**
   - Copy `config.env.example` to `.env`
   - Replace `your_discord_bot_token_here` with your actual bot token
   ```bash
   cp config.env.example .env
   ```
   - Edit `.env` and add your bot token:
   ```
   DISCORD_TOKEN=your_actual_bot_token_here
   ```

### Running the Bot

```bash
python main.py
```

The bot will connect to Discord and show "Bot has connected to Discord!" when successful.

## Usage Examples

### Basic Music Commands

```
!join                    # Join your current voice channel
!play despacito         # Search and play "despacito"
!play https://youtu.be/dQw4w9WgXcQ  # Play from YouTube URL
!pause                  # Pause the current song
!resume                 # Resume the current song
!skip                   # Skip to the next song
!queue                  # Show current queue
!volume 50              # Set volume to 50%
!stop                   # Stop playing and clear queue
!leave                  # Leave the voice channel
```

### Advanced Features

- **Queue Management**: Add multiple songs to create a playlist
- **Search**: Just type song names, the bot will search YouTube
- **URL Support**: Paste direct YouTube URLs
- **Volume Control**: Adjust volume from 0-100%
- **Shuffle**: Randomize the queue order
- **Beautiful Embeds**: Rich display with thumbnails and song info

## Troubleshooting

### Common Issues

1. **"FFmpeg not found" error**
   - Make sure FFmpeg is installed and in your system PATH
   - Restart your terminal/command prompt after installing FFmpeg

2. **"Bot not joining voice channel"**
   - Ensure the bot has "Connect" and "Speak" permissions
   - Check that you're in a voice channel when using `!join`

3. **"Error playing song"**
   - Check your internet connection
   - Some videos may be restricted or unavailable
   - Try a different song or URL

4. **"Bot not responding to commands"**
   - Verify the bot token is correct in your `.env` file
   - Check that the bot is online in your Discord server
   - Ensure the bot has "Send Messages" permission

### Getting Help

- Use `!musichelp` in Discord to see all available commands
- Check the console output for error messages
- Ensure all dependencies are installed correctly

## Technical Details

- **Framework**: discord.py 2.3.2
- **Audio**: PyNaCl for voice support
- **YouTube**: yt-dlp for video extraction
- **Environment**: python-dotenv for configuration
- **Audio Format**: Best quality audio streaming
- **Queue**: Thread-safe deque implementation

## Contributing

Feel free to submit issues, feature requests, or pull requests to improve the bot!

## License

This project is open source and available under the MIT License.

---

**Enjoy your music! 🎵** 