import discord
from typing import Optional, Dict, Any

class EmbedBuilder:
    """Utility class for creating Discord embeds"""
    
    @staticmethod
    def create_song_embed(title: str, description: str, color: discord.Color, 
                         thumbnail: Optional[str] = None, duration: Optional[int] = None,
                         position: Optional[int] = None) -> discord.Embed:
        """Create a song embed with consistent formatting"""
        embed = discord.Embed(title=title, description=description, color=color)
        
        if thumbnail:
            embed.set_thumbnail(url=thumbnail)
        
        if duration:
            embed.add_field(name="Duration", 
                          value=f"{duration//60}:{duration%60:02d}" if duration else "Unknown", 
                          inline=True)
        
        if position:
            embed.add_field(name="Position", value=f"#{position}", inline=True)
        
        return embed
    
    @staticmethod
    def create_queue_embed(queue_info: Dict[str, Any]) -> discord.Embed:
        """Create a queue display embed"""
        embed = discord.Embed(title="🎵 Music Queue", color=discord.Color.purple())
        
        # Current song
        if queue_info['current_song']:
            embed.add_field(
                name="🎵 Now Playing",
                value=f"**{queue_info['current_song']['title']}**",
                inline=False
            )
        
        # Queue
        if queue_info['queue']:
            queue_text = ""
            for i, song in enumerate(queue_info['queue'], 1):
                duration = f"{song['duration']//60}:{song['duration']%60:02d}" if song['duration'] else "Unknown"
                queue_text += f"**{i}.** {song['title']} ({duration})\n"
            
            embed.add_field(name="📋 Up Next", value=queue_text, inline=False)
        
        return embed
    
    @staticmethod
    def create_help_embed() -> discord.Embed:
        """Create a help command embed"""
        embed = discord.Embed(
            title="🎵 Music Bot Commands",
            description="Here are all the available commands:",
            color=discord.Color.blue()
        )
        
        commands_info = [
            ("!join", "Join a voice channel"),
            ("!play <song>", "Play a song from YouTube"),
            ("!pause", "Pause the current song"),
            ("!resume", "Resume the current song"),
            ("!stop", "Stop playing and clear the queue"),
            ("!skip", "Skip the current song"),
            ("!queue", "Show the current queue"),
            ("!leave", "Leave the voice channel"),
            ("!volume <0-100>", "Set the volume"),
            ("!clear", "Clear the queue"),
            ("!shuffle", "Shuffle the queue"),
            ("!musichelp", "Show this help message")
        ]
        
        for cmd, desc in commands_info:
            embed.add_field(name=cmd, value=desc, inline=False)
        
        return embed

class ErrorHandler:
    """Utility class for handling errors"""
    
    @staticmethod
    async def handle_command_error(ctx, error):
        """Handle command errors and send appropriate messages"""
        if isinstance(error, discord.ext.commands.CommandNotFound):
            await ctx.send("Command not found! Use `!musichelp` to see available commands.")
        elif isinstance(error, discord.ext.commands.MissingRequiredArgument):
            await ctx.send(f"Missing required argument: {error.param}")
        elif isinstance(error, discord.ext.commands.BadArgument):
            await ctx.send("Invalid argument provided. Please check your input.")
        else:
            await ctx.send(f"An error occurred: {str(error)}")

class ValidationUtils:
    """Utility class for input validation"""
    
    @staticmethod
    def validate_volume(volume: int) -> bool:
        """Validate volume input (0-100)"""
        return 0 <= volume <= 100
    
    @staticmethod
    def validate_url(url: str) -> bool:
        """Check if string is a valid URL"""
        return url.startswith(('http://', 'https://'))
    
    @staticmethod
    def format_duration(seconds: int) -> str:
        """Format duration in seconds to MM:SS format"""
        if not seconds:
            return "Unknown"
        return f"{seconds//60}:{seconds%60:02d}" 