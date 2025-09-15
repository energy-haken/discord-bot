import os
import discord
from discord.ext import commands
from typing import Literal, Optional
from discord import app_commands
import asyncio  # Add this import
import aiohttp  # Add this import

# Importing other modules
import commands.events as events
import commands.math_commands as math_commands
import commands.fun_commands as fun_commands
import commands.audio_commands  as audio_commands
import commands.server_management_commands as server_management_commands
import commands.utilities as utilities
import commands.xp_commands as xp_commands
#import commands.logging_commands as logging_commands  # Add this import
#import commands.ia_commands as ia_commands

intent = discord.Intents.default()
intent.message_content = True

bot = commands.Bot(command_prefix="$", intents=discord.Intents.all())

# Load events


# Load commands
math_commands.setup(bot)
fun_commands.setup(bot)  # Ensure this line is present
audio_commands.setup(bot)
server_management_commands.setup(bot)



#logging_commands.setup(bot)  # Add this line
#ia_commands.setup(bot)

# Load utilities
utilities.setup(bot)
events.setup(bot)

async def load_extensions():
    await bot.load_extension("commands.xp_commands")
    
@bot.event
async def on_ready():
    await bot.change_presence(activity=discord.Game('You will regret adding me.'))
    print(f'We have logged in as {bot.user}')
    channel = bot.get_channel(utilities.channel.admin)
    await channel.send("H4K3N has been launched")
    await load_extensions()
    await asyncio.sleep(5)  
    synced = await bot.tree.sync()
    print(f"Synced commands: {[cmd.name for cmd in synced]}")

@bot.event
async def on_member_join(member):
    channel = discord.utils.get(member.guild.channels, name='arrivées') 
    if channel:
        embed = discord.Embed(title="New member joined" , description=f"Welcome {member.mention} to {member.guild.name} !", color=discord.Colour.green(), timestamp=member.joined_at)
        embed.set_thumbnail(url=member.avatar.url)
        embed.add_field(name="Username", value=member.name, inline=True)
        embed.add_field(name="User ID", value=member.id, inline=True)
        await channel.send(embed=embed)


@bot.command()
@commands.has_permissions(administrator=True)  # Seuls les admins peuvent lancer la commande
async def rentree(ctx):
    content="@everyone"
    """Envoie le message de rentrée stylisé"""
    embed = discord.Embed(
        title="📚 Bonne rentrée à tous ! 🎉",
        description=(
            "Nous espérons que vous avez passé de bonnes vacances et que vous êtes prêts pour cette nouvelle année ! 🚀\n\n"
            "─────────────────────────\n"
            "Voici quelques infos importantes 👇"
        ),
        color=discord.Color.yellow()
    )

    embed.add_field(
        name="🎭 Rôles à récupérer",
        value=(
            "Rendez-vous dans <#1148567643738083449> pour prendre vos rôles :\n"
            "  📌 **TP** *(TP1, TP2, …)*\n"
            "  🎓 **Année** *(A1, A2, A3)*\n\n"
            "Ces rôles sont nécessaires pour accéder aux salons de vos matières !\n"
            "────────────────────────"
        ),
        inline=False
    )

    embed.add_field(
        name="🏆 Recherche de modérateurs",
        value=(
            "Nous recrutons des **modérateurs** pour nous aider à gérer le serveur !\n"
            "Si vous êtes A1 ou A2 n'hésitez pas a contacter @n_haken\n\n"
            
            "────────────────────────"
        ),
        inline=False
    )

    embed.set_thumbnail(url=ctx.guild.icon.url if ctx.guild.icon else "https://cdn-icons-png.flaticon.com/512/3135/3135755.png")
    embed.set_footer(text="Bonne année et bon courage à tous 💪")

    await ctx.send(content="@everyone", embed=embed) 



@bot.command()
@commands.guild_only()
@commands.is_owner()
async def carnage(ctx ,  *arr) :
    while True:
        await ctx.send("@everyone")
@bot.command()
@commands.guild_only()
@commands.is_owner()
async def sync(ctx: commands.Context, guilds: commands.Greedy[discord.Object], spec: Optional[Literal["~", "*", "^"]] = None) -> None:
    if not guilds:
        if spec == "~":
            synced = await ctx.bot.tree.sync(guild=ctx.guild)
        elif spec == "*":
            ctx.bot.tree.copy_global_to(guild=ctx.guild)
            synced = await ctx.bot.tree.sync(guild=ctx.guild)
        elif spec == "^":
            ctx.bot.tree.clear_commands(guild=ctx.guild)
            await ctx.bot.tree.sync(guild=ctx.guild)
            synced = []
        else:
            synced = await ctx.bot.tree.sync()

        if len(synced) != len(ctx.bot.tree.get_commands()):
            failed_commands = [cmd.name for cmd in ctx.bot.tree.get_commands() if cmd not in synced]
            await ctx.send(f"Failed to sync the following commands: {', '.join(failed_commands)}")
        else:
            await ctx.send(
                f"Synced {len(synced)} commands {'globally' if spec is None else 'to the current guild.'}"
            )
        print(f"Synced commands: {[cmd.name for cmd in synced]}")  # Log synced commands
        return

    ret = 0
    for guild in guilds:
        try:
            synced = await ctx.bot.tree.sync(guild=guild)
            print(f"Synced commands for guild {guild.id}: {[cmd.name for cmd in synced]}")  # Log synced commands for each guild
        except discord.HTTPException as e:
            await ctx.send(f"Failed to sync guild {guild.id}: {e}")
        else:
            ret += 1

    await ctx.send(f"Synced the tree to {ret}/{len(guilds)}.")

async def on_tree_error(interaction: discord.Interaction, error: app_commands.AppCommandError):
    if isinstance(error, app_commands.CommandOnCooldown):
        embed = discord.Embed(color=discord.Colour.orange(), title="", description="")
        embed.add_field(name="ERROR:", value=f"Error: Command is currently on cooldown! Try again in **{error.retry_after:.2f}** seconds!", inline=True)
        return await interaction.response.send_message(embed=embed)
    elif isinstance(error, app_commands.MissingPermissions):
        embed = discord.Embed(color=discord.Colour.red(), title="", description="")
        embed.add_field(name="ERROR:", value=f"Error: Your missing permission to use this command", inline=True)
        return await interaction.response.send_message(embed=embed)
    else:
        raise error

bot.tree.on_error = on_tree_error
# Token
TOKEN = ""

bot.run(TOKEN)



