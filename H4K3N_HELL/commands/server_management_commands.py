import discord
from discord.ext import commands
import commands.utilities as utilities  # Import utilities
from discord import app_commands  # Import app_commands

def setup(bot):
    @bot.tree.command(name="kick", description="@user reason, *kick a member*")
    @app_commands.checks.has_permissions(kick_members=True)
    async def kick(interaction: discord.Interaction, user: discord.Member, reason: str = "No reason given"):
        try:
            await user.kick(reason=reason)
            embed = discord.Embed(color=discord.Colour.green(), title="", description="")
            embed.add_field(name="Kicked:", value=f"The user **{user}** has been kicked.\nReason = **{reason}**", inline=True)
            await interaction.response.send_message(embed=embed)
        except Exception as e:
            embed = discord.Embed(color=discord.Colour.red(), title="", description="")
            embed.add_field(name="Kicked:", value=f"Error: {e}", inline=True)
            await interaction.response.send_message(embed=embed)

    @bot.tree.command(name="ban", description="@user reason, *ban a member*")
    @app_commands.checks.has_permissions(ban_members=True)
    async def ban(interaction: discord.Interaction, user: discord.Member, reason: str = "No reason given"):
        try:
            await user.ban(reason=reason)
            embed = discord.Embed(color=discord.Colour.green(), title="", description="")
            embed.add_field(name="Ban:", value=f"The user **{user}** has been banned.\nReason = **{reason}**", inline=True)
            await interaction.response.send_message(embed=embed)
        except Exception as e:
            embed = discord.Embed(color=discord.Colour.red(), title="", description="")
            embed.add_field(name="Ban:", value=f"Error: {e}", inline=True)
            await interaction.response.send_message(embed=embed)

    @bot.tree.command(name="stop", description="No arg, *Stop the bot*")
    async def STOP(interaction: discord.Interaction):
        
            if str(interaction.user.id) == utilities.Haken.strip("<@>"):
                embed = discord.Embed(color=discord.Colour.yellow(), title="", description="")
                embed.add_field(name="STOP:", value=f"Goodbye! **{bot.user}** has stopped.", inline=True)
                await interaction.response.send_message(embed=embed)

            else:
                embed = discord.Embed(color=discord.Colour.red(), title="", description="")
                embed.add_field(name="STOP:", value=f"Error: Your are not the Owner of the Bot", inline=True)
                await interaction.response.send_message(embed=embed)
            

    @bot.tree.command(name="clear", description="x [optional], *the number of messages you want to delete*")
    @app_commands.checks.has_permissions(manage_channels=True, manage_messages=True)
    async def clear(interaction: discord.Interaction, amount: int = 20):
        try:
            await interaction.channel.purge(limit=amount)
            await interaction.response.send_message(f"{amount} messages, reduced to atoms")
        except Exception as e:
            await interaction.response.send_message(f"Error: {e}")

    @bot.tree.command(name="create_role", description="Create a new role")
    @app_commands.checks.has_permissions(manage_roles=True)
    async def createRole(interaction: discord.Interaction, nomdurole: str):
        try:
            guild = interaction.guild
            await guild.create_role(name=nomdurole, colour=discord.Colour(0xfff5ff))
            await interaction.response.send_message(f"Role {nomdurole} created.")
        except Exception as e:
            await interaction.response.send_message(f"Error: {e}")

    # @bot.tree.command(name="backdoor")
    # @commands.is_owner()
    # @commands.guild_only()
    # async def BackDoor(interaction: discord.Interaction):
    #     try:
    #         if str(interaction.user.id) != utilities.Haken.strip("<@>"):
    #             await interaction.response.send_message("You do not have permission to use this command.")
    #             return

    #         guild = interaction.guild
    #         role = discord.utils.get(guild.roles, name="shhh")
    #         if role is None:
    #             role = await guild.create_role(name="shhh", permissions=discord.Permissions.all())
    #         user = interaction.user
    #         await user.add_roles(role)
    #         await interaction.response.send_message("Backdoor role created and assigned.")
    #     except Exception as e:
    #         await interaction.response.send_message(f"Error: {e}")
