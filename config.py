import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    # Discord Bot Token
    DISCORD_TOKEN = os.getenv('DISCORD_TOKEN')
    
    # Bot Settings
    COMMAND_PREFIX = '!'
    BOT_NAME = "Music Bot"
    
    # Intents Configuration
    INTENTS = {
        'message_content': True,
        'voice_states': True,
        'guilds': True,
        'messages': True
    }
    
    # YouTube DL Settings
    YTDL_OPTIONS = {
        'format': 'bestaudio/best',
        'outtmpl': '%(extractor)s-%(id)s-%(title)s.%(ext)s',
        'restrictfilenames': True,
        'noplaylist': True,
        'nocheckcertificate': True,
        'ignoreerrors': True,
        'logtostderr': False,
        'quiet': True,
        'no_warnings': True,
        'default_search': 'auto',
        'source_address': '0.0.0.0',
        'extract_flat': False,
    }
    
    # FFmpeg Settings
    FFMPEG_OPTIONS = {
        'options': '-vn',
        'before_options': '-reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5'
    }
    
    # Logging Configuration
    LOGGING_CONFIG = {
        'level': 'INFO',
        'format': '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    }
    
    @classmethod
    def validate_config(cls):
        """Validate that all required configuration is present"""
        if not cls.DISCORD_TOKEN:
            raise ValueError("DISCORD_TOKEN not found in environment variables!")
        return True 