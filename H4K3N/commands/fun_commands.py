import discord
from discord.ext import commands
import aiohttp
import random
from .emoji_list import emoji_dict
import os

def setup(bot):
    
    @bot.tree.command(name="help", description="Get help with the bot commands")
    @commands.guild_only()
    async def help(interaction: discord.Interaction):

        fun_pic = os.path.abspath(os.path.join(os.path.dirname(__file__), "../pictures/fun.png"))
        server_pic = os.path.abspath(os.path.join(os.path.dirname(__file__), "../pictures/moderator.png"))
        audio_pic = os.path.abspath(os.path.join(os.path.dirname(__file__), "../pictures/music.jpg"))


        embed_fun = discord.Embed(
            title="Fun Commands",
            description="Here are the fun commands you can use:",
            color=discord.Color.green()
        )
        embed_fun.add_field(name="/meme", value="Fetch a random meme", inline=False)
        embed_fun.add_field(name="/joke", value="Fetch a random joke", inline=False)
        embed_fun.add_field(name="/quote", value="Fetch a random quote", inline=False)
        embed_fun.add_field(name="/invite", value="Send an invite link to invite the bot to your server", inline=False)
        embed_fun.add_field(name="/poll", value="Create a poll", inline=False)
        embed_fun.add_field(name="/8ball", value="Ask the magic 8-ball a question", inline=False)
        embed_fun.add_field(name="/emojis", value="Send emojis from the database", inline=False)
        embed_fun.set_footer(text="Use /help to see all commands")
        embed_fun.set_thumbnail(url="attachment://fun.png")
        embed_fun.set_author(name=interaction.user.name, icon_url=interaction.user.avatar.url)
        

        embed_server = discord.Embed(
            title="Server Commands",
            description="Here are the server commands you can use:",
            color=discord.Color.orange()
        )
        embed_server.add_field(name="/ban", value="Ban a user from the server", inline=False)
        embed_server.add_field(name="/kick", value="Kick a user from the server", inline=False)
        embed_server.add_field(name="/stop", value="Stop the bot", inline=False)
        embed_server.add_field(name="/clear", value="Clear messages from a channel", inline=False)
        embed_server.add_field(name="/create_role", value="Create a role", inline=False)

        embed_server.set_footer(text="Use /help to see all commands")
        embed_server.set_thumbnail(url="attachment://moderator.png")
        embed_server.set_author(name=interaction.user.name, icon_url=interaction.user.avatar.url)

        embed_audio = discord.Embed(
            title="Audio Commands",
            description="Here are the audio commands you can use:",
            color=discord.Color.yellow()
        )
        embed_audio.add_field(name="/playsound", value="Play a song", inline=False)
        embed_audio.add_field(name="/join", value="Join a voice channel", inline=False)
        embed_audio.add_field(name="/leave", value="Leave a voice channel", inline=False)
        embed_audio.add_field(name="/pause", value="Pause the current song", inline=False)
        embed_audio.add_field(name="/soundlist", value="List all available sounds", inline=False)

        embed_audio.set_footer(text="Use /help to see all commands")
        embed_audio.set_thumbnail(url="attachment://pictures/music.png")
        embed_audio.set_author(name=interaction.user.name, icon_url=interaction.user.avatar.url)

        fun_file = discord.File(fun_pic, filename="fun.png")
        server_file = discord.File(server_pic, filename="moderator.png")
        audio_file = discord.File(audio_pic, filename="music.jpg")

        embed_fun.set_thumbnail(url="attachment://fun.png")
        embed_server.set_thumbnail(url="attachment://moderator.png")
        embed_audio.set_thumbnail(url="attachment://music.jpg")

        await interaction.response.send_message(
            embeds=[embed_fun, embed_server, embed_audio],
            files=[fun_file, server_file, audio_file]
        )

    @bot.tree.command(name="emojis", description="(emoji_name ... *send a emoji from his database. you can send how many emojis you want*)")
    @commands.guild_only()
    async def emojis(interaction: discord.Interaction, emoji_names: str):
        emoji_list = emoji_names.split()
        response = ""
        for emoji_name in emoji_list:
            emoji_value = emoji_dict.get(emoji_name, None)
            if emoji_value:
                response += emoji_value
            else:
                await interaction.response.send_message(f"Valeur incorrect : {emoji_dict}")
                return
        await interaction.response.send_message(response)

    @bot.tree.command(name="meme", description="Fetch a random meme")
    @commands.guild_only()
    async def meme(interaction: discord.Interaction):
        async with aiohttp.ClientSession() as session:
            async with session.get("https://meme-api.com/gimme") as response:
                data = await response.json()
                meme_url = data["url"]
                await interaction.response.send_message(meme_url)

    @bot.tree.command(name="joke", description="Fetch a random joke")
    @commands.guild_only()
    async def joke(interaction: discord.Interaction):
        async with aiohttp.ClientSession() as session:
            async with session.get("https://official-joke-api.appspot.com/random_joke") as response:
                data = await response.json()
                joke_text = f"{data['setup']} - {data['punchline']}"
                await interaction.response.send_message(joke_text)

    @bot.tree.command(name="quote", description="Fetch a random quote")
    @commands.guild_only()
    async def quote(interaction: discord.Interaction):
        async with aiohttp.ClientSession() as session:
            async with session.get("https://api.quotable.io/random") as response:
                data = await response.json()
                quote_text = f"{data['content']} - {data['author']}"
                await interaction.response.send_message(quote_text)

    @bot.tree.command(name="invite", description="Send an invite link to invite the bot to your server")
    @commands.guild_only()
    async def invite(interaction: discord.Interaction):
        embed1 = discord.Embed(
            title="All the bots:",
            description="Click the links below to invite one of them to your server!",
            color=discord.Color.blue()
        )
        embed1.add_field(name="H4K3N", value="[Invite H4K3N](https://discord.com/oauth2/authorize?client_id=1155912123835240568)", inline=False)
        embed1.set_thumbnail(url=bot.user.avatar.url)

        HellbotId = "<@1092072384426692698>"
        SlettoId = "<@1337030412584878171>"

        Hellbot = await bot.fetch_user(1092072384426692698)
        Sletto = await bot.fetch_user(1337030412584878171)

        embed2 = discord.Embed(
            title="All the bots:",
            description="Click the links below to invite one of them to your server!",
            color=discord.Color.red()
        )
        embed2.add_field(name="H4K3N HELL BOT", value="[Invite H4K3N HELL BOT](https://discord.com/oauth2/authorize?client_id=1092072384426692698)", inline=False)
        embed2.set_thumbnail(url=Hellbot.avatar.url)

        embed3 = discord.Embed(
            title="All the bots:",
            description="Click the links below to invite one of them to your server!",
            color=discord.Color.yellow()
        )
        embed3.add_field(name="Sletto", value="[Invite Sletto](https://discord.com/oauth2/authorize?client_id=1337030412584878171)", inline=False)
        embed3.set_thumbnail(url=Sletto.avatar.url)

        await interaction.response.send_message(embeds=[embed1, embed2, embed3])

# POLL COMMAND

    @bot.tree.command(name="poll", description="Create a poll")
    async def poll(interaction: discord.Interaction, question: str, number_of_options: int):
        if number_of_options < 2:
            await interaction.response.send_message("You need at least two options.")
            return
        if number_of_options > 10:
            await interaction.response.send_message("You can have a maximum of 10 options.")
            return
        for i in range(number_of_options):
            if i == 0:
                await interaction.response.send_message(f"Please provide option {i + 1}:")
            else:
                await interaction.followup.send(f"Please provide option {i + 1}:")
            try:
                response = await bot.wait_for(
                    "message",
                    timeout=60.0,
                    check=lambda m: m.author == interaction.user and m.channel == interaction.channel
                )
            except asyncio.TimeoutError:
                await interaction.response.send_message("You took too long to respond.")
                return
            if i == 0:
                options = [response.content]
            else:
                options.append(response.content)
        embed = discord.Embed(title=question, color=discord.Color.blue())
        for i, option in enumerate(options):
            embed.add_field(name=f"Option {i + 1}", value=option, inline=False)
        await interaction.followup.send("Poll created!")
        poll_message = await interaction.channel.send(embed=embed)
        for i in range(number_of_options):
            emoji = f"{i + 1}\u20e3"  # Unicode for numeric emojis (e.g., "1️⃣", "2️⃣")
            await poll_message.add_reaction(emoji)
        await interaction.response.send_message("Poll created!")
       


    @bot.tree.command(name="8ball", description="Ask the magic 8-ball a question")
    async def eight_ball(interaction: discord.Interaction, question: str):
        responses = [
            "Yes",
            "No",
            "Maybe",
            "Ask again later",
            "Definitely",
            "Absolutely not",
            "I wouldn't count on it",
            "It's certain",
            "Don't hold your breath",
            "Yes, in due time"
        ]
        answer = random.choice(responses)
        await interaction.response.send_message(f"🎱 {answer}")

