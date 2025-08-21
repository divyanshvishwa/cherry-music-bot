import discord
from discord.ext import commands
from music_player import MusicPlayer
from utils import EmbedBuilder, ValidationUtils

class MusicCommands(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.music_player = MusicPlayer()

    @commands.command(name='join', help='Join a voice channel')
    async def join(self, ctx):
        if ctx.author.voice is None:
            await ctx.send("You are not connected to a voice channel!")
            return

        channel = ctx.author.voice.channel
        if ctx.voice_client is not None:
            await ctx.voice_client.move_to(channel)
        else:
            await channel.connect()

        self.music_player.voice_client = ctx.voice_client
        self.music_player.set_loop(self.bot.loop)
        await ctx.send(f"Joined {channel.name}")

    @commands.command(name='play', help='Play a song from YouTube')
    async def play(self, ctx, *, query):
        if ctx.author.voice is None:
            await ctx.send("You are not connected to a voice channel!")
            return

        if ctx.voice_client is None:
            channel = ctx.author.voice.channel
            voice_client = await channel.connect()  # ✅ FIXED: capture the connected client
            self.music_player.voice_client = voice_client
            self.music_player.set_loop(self.bot.loop)

        try:
            song_data = await self.music_player.add_to_queue(ctx, query)

            embed = EmbedBuilder.create_song_embed(
                title="🎵 Added to Queue",
                description=f"**{song_data['title']}**",
                color=discord.Color.green(),
                thumbnail=song_data['thumbnail'],
                duration=song_data['duration'],
                position=len(self.music_player.queue)
            )

            await ctx.send(embed=embed)

            if not self.music_player.is_playing:
                next_song = await self.music_player.play_next(ctx)
                if next_song:
                    embed = EmbedBuilder.create_song_embed(
                        title="🎵 Now Playing",
                        description=f"**{next_song['title']}**",
                        color=discord.Color.blue(),
                        thumbnail=next_song['thumbnail'],
                        duration=next_song['duration']
                    )
                    await ctx.send(embed=embed)

        except Exception as e:
            await ctx.send(f"Error playing song: {str(e)}")

    @commands.command(name='pause', help='Pause the current song')
    async def pause(self, ctx):
        if self.music_player.pause():
            await ctx.send("⏸️ Paused the music")
        else:
            await ctx.send("Nothing is currently playing!")

    @commands.command(name='resume', help='Resume the current song')
    async def resume(self, ctx):
        if self.music_player.resume():
            await ctx.send("▶️ Resumed the music")
        else:
            await ctx.send("Nothing is currently paused!")

    @commands.command(name='stop', help='Stop playing and clear the queue')
    async def stop(self, ctx):
        if ctx.voice_client is None:
            await ctx.send("I'm not connected to a voice channel!")
            return

        self.music_player.stop()
        await ctx.send("⏹️ Stopped playing and cleared the queue")

    @commands.command(name='skip', help='Skip the current song')
    async def skip(self, ctx):
        if self.music_player.skip():
            await ctx.send("⏭️ Skipped the current song")
            await self.music_player.play_next(ctx)
        else:
            await ctx.send("Nothing is currently playing!")

    @commands.command(name='queue', help='Show the current queue')
    async def queue(self, ctx):
        queue_info = self.music_player.get_queue_info()

        if not queue_info['queue'] and not queue_info['current_song']:
            await ctx.send("The queue is empty!")
            return

        embed = EmbedBuilder.create_queue_embed(queue_info)
        await ctx.send(embed=embed)

    @commands.command(name='leave', help='Leave the voice channel')
    async def leave(self, ctx):
        if ctx.voice_client is None:
            await ctx.send("I'm not connected to a voice channel!")
            return

        await ctx.voice_client.disconnect()
        self.music_player.voice_client = None
        self.music_player.stop()
        await ctx.send("👋 Left the voice channel")

    @commands.command(name='volume', help='Set the volume (0-100)')
    async def volume(self, ctx, volume: int):
        if ctx.voice_client is None:
            await ctx.send("I'm not connected to a voice channel!")
            return

        if not ValidationUtils.validate_volume(volume):
            await ctx.send("Volume must be between 0 and 100!")
            return

        self.music_player.set_volume(volume)
        await ctx.send(f"🔊 Volume set to {volume}%")

    @commands.command(name='clear', help='Clear the queue')
    async def clear(self, ctx):
        self.music_player.clear_queue()
        await ctx.send("🗑️ Queue cleared!")

    @commands.command(name='shuffle', help='Shuffle the queue')
    async def shuffle(self, ctx):
        if self.music_player.shuffle_queue():
            await ctx.send("🔀 Queue shuffled!")
        else:
            await ctx.send("The queue is empty!")

    @commands.command(name='nowplaying', help='Show the currently playing song')
    async def nowplaying(self, ctx):
        song = self.music_player.current_song
        if song:
            embed = EmbedBuilder.create_song_embed(
                title="🎵 Now Playing",
                description=f"**{song['title']}**",
                color=discord.Color.blue(),
                thumbnail=song['thumbnail'],
                duration=song['duration']
            )
            await ctx.send(embed=embed)
        else:
            await ctx.send("Nothing is currently playing!")

    @commands.command(name='musichelp', help='Show all available commands')
    async def help_command(self, ctx):
        embed = EmbedBuilder.create_help_embed()
        await ctx.send(embed=embed)

async def setup(bot):
    await bot.add_cog(MusicCommands(bot))
