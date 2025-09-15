import discord
from discord.ext import commands
import aiohttp
import random
from .emoji_list import emoji_dict

def setup(bot):
    @bot.tree.command(name="helpme", description="(*a list of all my commands*)")
    @commands.guild_only()
    async def helpme(interaction: discord.Interaction):
        embed1 = discord.Embed(color=discord.Colour.green(), title="", description="")
        embed1.add_field(name="MATHEMATICS COMMANDS:", value=f"""
        addition   (x y ... more , *add the number you enter with the next one*)
        soustraction (x y ... more , *remove the number you enter with the next one*)
        multiplication (x y ... more, *multiply the number you enter with the next one*)
        division  (x y ... more , *divise the number you enter with the next one*)
        base2  (A number in Base10 , *convert from base10 to base2*)
        base10  (A number in Base2, *convert from base2 to base10*)
        convert (x y , *x = the base you want, y = the number you want to convert*) 
        """)
        embed2 = discord.Embed(color=discord.Colour.blue(), title="", description="")
        embed2.add_field(name="FUN COMMANDS:", value=f"""
        emojis (emoji_name ... *send a emoji from his database. you can send how many emojis you want*)  
        doubt (*send a gif for showing you doubt*) 
        cheh (*Show them*) 
        quoi (*don't end your message with that*) 
        quoicoubeh (*just don't...*) 
        meme (*Fetch a random meme*)
        joke (*Fetch a random joke*)
        quote (*Fetch a random quote*)
        """)
        embed3 = discord.Embed(color=discord.Colour.purple(), title="", description="")
        embed3.add_field(name="MODERATOR COMMANDS:", value=f"""                            
        kick   (@user reason, *kick a member*)
        ban  (@user reason  , *ban a member*)
        clear (x [optional], *the number of messages you want to delete*)                     
        STOP (No arg, *Stop the bot*)
        """)
        embed5 = discord.Embed(color=discord.Colour.yellow(), title="", description="")
        embed5.add_field(name="OTHER COMMANDS:", value=f"""                            
        inviteLink (*send an invite link to invite the bots to your server !*)
        helpme (*a list of all my commands*)  
                                  
        """)
        embed4 = discord.Embed(color=discord.Colour.orange(), title="", description="")
        embed4.add_field(name="AUDIO COMMANDS:", value=f"""
        join (*join the vocal you are in.. *)    
        leave (*leave the vocal*)  
        playsound (sound_name , *play a sound from the sound database*)
        pause (*pause the sound*)
        soundlist (*show the list of all the sounds*)
        """)
        await interaction.response.send_message(embeds=[embed1, embed2, embed3, embed4 , embed5])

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

    @bot.tree.command(name="sletto" , description="SLETTO")
    @commands.guild_only()
    async def sletto(interaction: discord.Interaction):
        await interaction.response.send_message(":bullettrain_side:")

