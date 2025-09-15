import discord
from discord.ext import commands

@bot.event
async def on_member_join(member):
    channel = discord.utils.get(member.guild.channels, name='arrivées') 
    if channel:
        embed = discord.Embed(title="New member joined" , description=f"Welcome {member.mention} to {member.guild.name} !", color=discord.Colour.green(), timestamp=member.joined_at)
        embed.set_thumbnail(url=member.avatar.url)
        embed.add_field(name="Username", value=member.name, inline=True)
        embed.add_field(name="User ID", value=member.id, inline=True)
        await channel.send(embed=embed)