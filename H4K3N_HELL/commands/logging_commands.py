import discord
from discord.ext import commands
import os
import json
from datetime import datetime

def setup(bot):
    @bot.event
    async def on_message(message):
        if message.author == bot.user:
            return

        guild_name = message.guild.name.replace(" ", "_").replace("/", "_")
        channel_name = message.channel.name
        log_dir = "logs"
        if not os.path.exists(log_dir):
            os.makedirs(log_dir)

        log_file = os.path.join(log_dir, f"{guild_name}.json")
        attachments = [attachment.url for attachment in message.attachments]
        log_entry = {
            "timestamp": datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            "author": str(message.author),
            "channel": channel_name,
            "content": message.content,
            "attachments": attachments
        }

        if os.path.exists(log_file):
            with open(log_file, "r", encoding="utf-8") as f:
                logs = json.load(f)
        else:
            logs = []

        logs.append(log_entry)

        with open(log_file, "w", encoding="utf-8") as f:
            json.dump(logs, f, indent=4)

        await bot.process_commands(message)

    @bot.event
    async def on_message_delete(message):
        if message.author == bot.user:
            return

        guild_name = message.guild.name.replace("/", "_")
        channel_name = message.channel.name
        log_dir = "logs"
        if not os.path.exists(log_dir):
            os.makedirs(log_dir)

        log_file = os.path.join(log_dir, f"{guild_name}.json")
        if os.path.exists(log_file):
            with open(log_file, "r", encoding="utf-8") as f:
                logs = json.load(f)
        else:
            logs = []

        for log in logs:
            if log["author"] == str(message.author) and log["channel"] == channel_name and log["content"] == message.content:
                log["deleted_at"] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                break

        with open(log_file, "w", encoding="utf-8") as f:
            json.dump(logs, f, indent=4)

    @bot.event
    async def on_message_edit(before, after):
        if before.author == bot.user:
            return

        guild_name = before.guild.name.replace(" ", "_").replace("/", "_")
        channel_name = before.channel.name
        log_dir = "logs"
        if not os.path.exists(log_dir):
            os.makedirs(log_dir)

        log_file = os.path.join(log_dir, f"{guild_name}.json")
        if os.path.exists(log_file):
            with open(log_file, "r", encoding="utf-8") as f:
                logs = json.load(f)
        else:
            logs = []

        for log in logs:
            if log["author"] == str(before.author) and log["channel"] == channel_name and log["content"] == before.content:
                log["edited_at"] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                log["new_content"] = after.content
                break

        with open(log_file, "w", encoding="utf-8") as f:
            json.dump(logs, f, indent=4)
