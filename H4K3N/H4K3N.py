import discord


from discord.ext import commands
from discord import app_commands
from discord.ext.commands import Bot
from typing import Literal, Optional

# Importing other modules

import commands.fun_commands as fun_commands
import commands.audio_commands  as audio_commands
import commands.server_management_commands as server_management_commands
import commands.utilities as utilities



Haken = "<@343307778418540544>"


bot = Bot(command_prefix='$', intents = discord.Intents.all())

fun_commands.setup(bot)
audio_commands.setup(bot)
server_management_commands.setup(bot)
utilities.setup(bot)
    


@bot.event
async def on_ready():
    print(f'Bot Name: {bot.user}')
    await bot.tree.sync()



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

        await ctx.send(
            f"Synced {len(synced)} commands {'globally' if spec is None else 'to the current guild.'}"
        )
        return

    ret = 0
    for guild in guilds:
        try:
            await ctx.bot.tree.sync(guild=guild)
        except discord.HTTPException:
            pass
        else:
            ret += 1

    await ctx.send(f"Synced the tree to {ret}/{len(guilds)}.")

    


TOKEN2 = ""



@bot.event
async def on_ready():
    await bot.change_presence(activity = discord.Game('Flying on my way to help you.'))
    

bot.run(TOKEN2)
