import discord
from discord.ext import commands
import asyncio
import logging
import ssl
import certifi

# Import our modules
from config import Config
from utils import ErrorHandler

# Configure SSL context to handle certificate issues
ssl_context = ssl.create_default_context(cafile=certifi.where())
ssl_context.check_hostname = False
ssl_context.verify_mode = ssl.CERT_NONE

# Configure logging
logging.basicConfig(
    level=getattr(logging, Config.LOGGING_CONFIG['level']),
    format=Config.LOGGING_CONFIG['format']
)
logger = logging.getLogger('discord')

# Bot setup
intents = discord.Intents.default()
intents.voice_states = True
intents.guilds = True
intents.messages = True
intents.message_content = True

bot = commands.Bot(command_prefix=Config.COMMAND_PREFIX, intents=intents)

@bot.event
async def on_ready():
    print(f'{bot.user} has connected to Discord!')
    await bot.change_presence(activity=discord.Game(name="!musichelp for commands"))

@bot.event
async def on_command_error(ctx, error):
    await ErrorHandler.handle_command_error(ctx, error)

async def setup_extensions():
    """Load all command extensions"""
    await bot.load_extension('commands')

# Run the bot
if __name__ == "__main__":
    try:
        # Validate configuration
        Config.validate_config()
        
        # Setup extensions
        asyncio.run(setup_extensions())
        
        # Run the bot
        bot.run(Config.DISCORD_TOKEN)
        
    except ValueError as e:
        print(f"Configuration Error: {e}")
        print("Please create a .env file with your Discord bot token.")
        exit(1)
    except Exception as e:
        print(f"Error starting bot: {e}")
        exit(1) 