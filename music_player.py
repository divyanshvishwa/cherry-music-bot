import discord
import asyncio
import yt_dlp
from collections import deque
import logging
import ssl
import certifi
import urllib3

# Disable SSL warnings
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# Configure SSL context
ssl_context = ssl.create_default_context(cafile=certifi.where())
ssl_context.check_hostname = False
ssl_context.verify_mode = ssl.CERT_NONE

# YouTube DL options
ytdl_format_options = {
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
    'nocheckcertificate': True,
    'ignoreerrors': True,
    'no_warnings': True,
    'quiet': True,
}

ytdl = yt_dlp.YoutubeDL(ytdl_format_options)

# FFmpeg options
ffmpeg_options = {
    'options': '-vn',
    'before_options': '-reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5'
}

class YTDLSource(discord.PCMVolumeTransformer):
    def __init__(self, source, *, data, volume=0.5):
        super().__init__(source, volume)
        self.data = data
        self.title = data.get('title')
        self.url = data.get('url')
        self.duration = data.get('duration')
        self.thumbnail = data.get('thumbnail')

    @classmethod
    async def from_url(cls, url, *, loop=None, stream=False):
        loop = loop or asyncio.get_event_loop()
        data = await loop.run_in_executor(None, lambda: ytdl.extract_info(url, download=not stream))
        
        if 'entries' in data:
            data = data['entries'][0]

        filename = data['url'] if stream else ytdl.prepare_filename(data)
        return cls(discord.FFmpegPCMAudio(filename, **ffmpeg_options), data=data)

class MusicPlayer:
    def __init__(self):
        self.queue = deque()
        self.current_song = None
        self.voice_client = None
        self.is_playing = False
        self.is_paused = False
        self.volume = 1.0
        self.loop = None

    def set_loop(self, loop):
        self.loop = loop

    async def add_to_queue(self, ctx, query):
        """Add a song to the queue"""
        if not query.startswith('http'):
            search_query = f"ytsearch:{query}"
        else:
            search_query = query
        
        try:
            async with ctx.typing():
                player = await YTDLSource.from_url(search_query, loop=self.loop, stream=True)
                
                song_data = {
                    'title': player.title,
                    'url': player.url,
                    'duration': player.duration,
                    'thumbnail': player.thumbnail,
                    'player': player
                }
                
                self.queue.append(song_data)
                return song_data
                
        except Exception as e:
            raise Exception(f"Error adding song to queue: {str(e)}")

    async def play_next(self, ctx):
        """Play the next song in the queue"""
        if not self.queue:
            self.is_playing = False
            self.current_song = None
            return
        
        self.is_playing = True
        self.is_paused = False
        
        song_data = self.queue.popleft()
        self.current_song = song_data
        
        try:
            self.voice_client.play(
                song_data['player'],
                after=lambda e: asyncio.run_coroutine_threadsafe(self.play_next(ctx), self.loop)
            )
            return song_data
            
        except Exception as e:
            await ctx.send(f"Error playing song: {str(e)}")
            await self.play_next(ctx)

    def pause(self):
        """Pause the current song"""
        if self.voice_client and self.voice_client.is_playing():
            self.voice_client.pause()
            self.is_paused = True
            return True
        return False

    def resume(self):
        """Resume the current song"""
        if self.voice_client and self.voice_client.is_paused():
            self.voice_client.resume()
            self.is_paused = False
            return True
        return False

    def stop(self):
        """Stop playing and clear queue"""
        if self.voice_client:
            self.voice_client.stop()
        self.queue.clear()
        self.is_playing = False
        self.current_song = None

    def skip(self):
        """Skip the current song"""
        if self.voice_client and self.voice_client.is_playing():
            self.voice_client.stop()
            return True
        return False

    def set_volume(self, volume):
        """Set the volume (0-100)"""
        self.volume = volume / 100.0
        if self.voice_client and self.voice_client.source:
            self.voice_client.source.volume = self.volume

    def clear_queue(self):
        """Clear the queue"""
        self.queue.clear()

    def shuffle_queue(self):
        """Shuffle the queue"""
        if self.queue:
            import random
            queue_list = list(self.queue)
            random.shuffle(queue_list)
            self.queue = deque(queue_list)
            return True
        return False

    def get_queue_info(self):
        """Get information about current song and queue"""
        info = {
            'current_song': self.current_song,
            'queue': list(self.queue),
            'is_playing': self.is_playing,
            'is_paused': self.is_paused,
            'volume': self.volume * 100
        }
        return info 