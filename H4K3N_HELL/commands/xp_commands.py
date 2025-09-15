import discord
from discord.ext import commands
from discord import app_commands
import json
import os
import random
import time

XP_FILE = "xp.json"
XP_COOLDOWN = 60  # secondes entre gains d'XP
MIN_XP = 5
MAX_XP = 15

# 📌 Associe les niveaux aux IDs de rôles de ton serveur
ROLE_REWARDS = {
    5: 1412417615984328795,   # rôle "Actif"
    10: 1412418051894149130,  # rôle "Pilier"
    20: 1412418211001143440   # rôle "Ancien Sage"
}

# Chargement / création du fichier XP
if os.path.exists(XP_FILE):
    try:
        with open(XP_FILE, "r", encoding="utf-8") as f:
            xp_data = json.load(f)
    except (json.JSONDecodeError, Exception):
        xp_data = {}
else:
    xp_data = {}

def save_xp(xp_data):
    print("[XP] Sauvegarde des données XP...")
    with open(XP_FILE, "w", encoding="utf-8") as f:
        json.dump(xp_data, f, indent=4, ensure_ascii=False)
        print("[XP] Données XP sauvegardées.")

def xp_for_level(level: int) -> int:
    return 5 * (level ** 2) + 50 * level + 100

def xp_to_level(total_xp: int) -> int:
    lvl = 0
    remaining = total_xp
    while remaining >= xp_for_level(lvl):
        remaining -= xp_for_level(lvl)
        lvl += 1
    return lvl

def xp_needed_for_next_level(total_xp: int) -> int:
    lvl = xp_to_level(total_xp)
    used = sum(xp_for_level(l) for l in range(lvl))
    return used + xp_for_level(lvl) - total_xp

class XPCommands(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot

   

    async def give_role_reward(self, member: discord.Member, level: int):
        """Assigne un rôle en fonction du niveau atteint et notifie l'admin au niveau 5"""
        if level in ROLE_REWARDS:
            role_id = ROLE_REWARDS[level]
            role = member.guild.get_role(role_id)
            if role:
                await member.add_roles(role, reason=f"Niveau {level} atteint")
                try:
                    await member.send(
                        f"👏 Félicitations ! Tu as atteint le niveau {level} et gagné le rôle **{role.name}** 🎉"
                    )
                except discord.Forbidden:
                    pass
            else:
                print(f"[XP] Le rôle {role_id} n'existe pas sur {member.guild.name}")
        # Envoi d'un MP à l'admin si niveau 5 atteint
        if level == 5:
            admin_id = 343307778418540544  # Remplace par ton ID Discord
            admin = member.guild.get_member(admin_id)
            if admin:
                try:
                    await admin.send(f"{member.display_name} ({member.mention}) a atteint le niveau 5 sur {member.guild.name} ! tu lui dois un snack !")
                except Exception:
                    print(f"[XP] Impossible d'envoyer le MP à l'admin.")

    # 📌 Slash command : /rank
    @app_commands.command(name="rank", description="Voir ton niveau et ton XP")
    async def rank(self, interaction: discord.Interaction, member: discord.Member = None):
        member = member or interaction.user
        guild_id = str(interaction.guild.id)
        user_id = str(member.id)
        # Recharge xp_data depuis le fichier
        try:
            with open(XP_FILE, "r", encoding="utf-8") as f:
                xp_data_file = json.load(f)
        except Exception:
            xp_data_file = {}
        if guild_id not in xp_data_file or user_id not in xp_data_file[guild_id]:
            await interaction.response.send_message(
                f"{member.display_name} n’a pas encore d’XP.", ephemeral=True
            )
            return
        xp = xp_data_file[guild_id][user_id]["xp"]
        level = xp_to_level(xp)
        need = xp_needed_for_next_level(xp)
        await interaction.response.send_message(
            f"{member.mention} — Niveau **{level}**, **{xp} XP** (reste {need} XP pour monter)."
        )

    # 📌 Slash command : /leaderboard
    @app_commands.command(name="leaderboard", description="Voir le classement XP du serveur")
    @commands.guild_only()
    async def leaderboard(self, interaction: discord.Interaction, top: int = 10):
        guild_id = str(interaction.guild.id)
        # Recharge xp_data depuis le fichier
        try:
            with open(XP_FILE, "r", encoding="utf-8") as f:
                xp_data_file = json.load(f)
        except Exception:
            xp_data_file = {}
        if guild_id not in xp_data_file or not xp_data_file[guild_id]:
            await interaction.response.send_message("Aucun membre n’a encore d’XP ici.")
            return
        sorted_users = sorted(
            xp_data_file[guild_id].items(),
            key=lambda item: item[1]["xp"],
            reverse=True
        )
        top_n = sorted_users[:min(top, 20)]
        embed = discord.Embed(
            title=f"🏆 Leaderboard — Top {len(top_n)}",
            color=discord.Color.blurple()
        )
        desc = ""
        rank = 1
        for user_id, data in top_n:
            member = interaction.guild.get_member(int(user_id))
            name = member.display_name if member else f"ID {user_id}"
            xp = data["xp"]
            level = xp_to_level(xp)
            desc += f"**#{rank}** • {name} — Niveau **{level}** ({xp} XP)\n"
            rank += 1
        embed.description = desc
        await interaction.response.send_message(embed=embed)

async def setup(bot: commands.Bot):
    await bot.add_cog(XPCommands(bot))
