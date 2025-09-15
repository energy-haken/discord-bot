import discord
import os
from discord.ext import commands

def setup(bot):
    @bot.tree.command(name="playsound", description="(sound_name , *play a sound from the sound database*)")
    async def play_sound(interaction: discord.Interaction, sound_to_play: str):
        try:
            if interaction.user.voice:
                channel = interaction.user.voice.channel
                if interaction.guild.voice_client is None:
                    await channel.connect()
                elif interaction.guild.voice_client.channel != channel:
                    await interaction.guild.voice_client.move_to(channel)
                
                voice_channel = interaction.guild.voice_client
                audio_path = os.path.join("Son", f"{sound_to_play}.mp3")
                
                if not os.path.isfile(audio_path):
                    await interaction.response.send_message(f"Audio file not found: {audio_path}")
                    print(f"Audio file not found: {audio_path}")
                    return
                
                try:
                    source = discord.FFmpegPCMAudio(audio_path)
                    voice_channel.play(source)
                    await interaction.response.send_message(f"Playing sound: {sound_to_play}")
                    print(f"Playing sound: {sound_to_play}")
                except discord.errors.ClientException as e:
                    await interaction.response.send_message(f"An error occurred: {e}")
                    print(f"An error occurred: {e}")
                except Exception as e:
                    await interaction.response.send_message(f"An unexpected error occurred: {e}")
                    print(f"An unexpected error occurred: {e}")
            else:
                await interaction.response.send_message("You need to be in a voice channel to play a sound.")
        except Exception as e:
            await interaction.response.send_message(f"Error: {e}")

    @bot.tree.command(name="pause", description="(*pause the sound*)")
    async def pause(interaction: discord.Interaction):
        try:
            voice_client = interaction.guild.voice_client
            if voice_client.is_playing():
                await voice_client.pause()
                await interaction.response.send_message("Paused the song.")
            else:
                await interaction.response.send_message("The bot is not playing anything at the moment.")
        except Exception as e:
            await interaction.response.send_message(f"Error: {e}")

    @bot.tree.command(name="soundlist", description="(*show the list of all the sounds*)")
    async def SoundList(interaction: discord.Interaction):
        try:
            path = "Son"
            l_files = os.listdir(path)
            files_to_send = [file for file in l_files if os.path.isfile(os.path.join(path, file))]
            print(files_to_send)
            if files_to_send:
                await interaction.response.send_message(f"\n".join(files_to_send))
            else:
                await interaction.response.send_message("No files found in the directory.")
        except Exception as e:
            await interaction.response.send_message(f"Error: {e}")

    @bot.tree.command(name="join", description="(*join the vocal you are in.. even if i can't do anything **But i will listen to you :3***)")
    async def join(interaction: discord.Interaction):
        try:
            if interaction.user.voice:
                channel = interaction.user.voice.channel
                if interaction.guild.voice_client is None:
                    await channel.connect()
                elif interaction.guild.voice_client.channel != channel:
                    await interaction.guild.voice_client.move_to(channel)
                await interaction.response.send_message(f"Joined {channel}")
            else:
                await interaction.response.send_message("You need to be in a voice channel to use this command.")
        except Exception as e:
            await interaction.response.send_message(f"Error: {e}")

    @bot.tree.command(name="leave", description="(*leave the vocal you are in..*)")
    async def leave(interaction: discord.Interaction):
        try:
            voice_client = interaction.guild.voice_client
            if voice_client:
                await voice_client.disconnect()
                await interaction.response.send_message("Disconnected from the voice channel.")
            else:
                await interaction.response.send_message("I'm not connected to any voice channel.")
        except Exception as e:
            await interaction.response.send_message(f"Error: {e}")