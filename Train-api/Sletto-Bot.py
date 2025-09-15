import discord
import json
import requests
from discord.ext import commands, tasks
from discord import app_commands
from discord.ext.commands import Bot
from typing import Literal, Optional
from datetime import datetime, timedelta

Haken = "<@>"

API_KEY = ""
STOP_AREA_ID = "stop_area:SNCF:87212027"

# 🕒 Obtenir l'heure actuelle au format YYYYMMDDTHHMMSS
current_time = datetime.now().strftime("%Y%m%dT%H%M%S")

URL = f"https://api.sncf.com/v1/coverage/sncf/stop_areas/{STOP_AREA_ID}/departures?datetime={current_time}"

bot = Bot(command_prefix='$', intents=discord.Intents.all())

@bot.event
async def on_ready():
    print(f'Bot Name: {bot.user}')
    await bot.tree.sync()
    check_lines.start()
    #await get_slettoed()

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

    @bot.tree.command(name="stop", description="No arg, *Stop the bot*")
    async def STOP(interaction: discord.Interaction):
        
            if str(interaction.user.id) == Haken.strip("<@>"):
                embed = discord.Embed(color=discord.Colour.yellow(), title="", description="")
                embed.add_field(name="STOP:", value=f"Goodbye! **{bot.user}** has stopped.", inline=True)
                await interaction.response.send_message(embed=embed)

            else:
                embed = discord.Embed(color=discord.Colour.red(), title="", description="")
                embed.add_field(name="STOP:", value=f"Error: Your are not the Owner of the Bot", inline=True)
                await interaction.response.send_message(embed=embed)
            


@bot.tree.command(name="next_passage", description="Display the next passage based on the current time")
@commands.guild_only()
async def next_passage(interaction: discord.Interaction , train_type: Optional[str] = None):
    departures = get_departures()
    limit = 10
    train_departures = []
    valid_train_type = ["TGV INOUI" , "TER" , "FLUO", "OUIGO"]

    if train_type:
        if train_type not in valid_train_type:
            await interaction.response.send_message("Invalid train type. Valid train types are: TGV INOUI, TER, FLUO, OUIGO", ephemeral=True)
            return
        else:
                
            while not train_departures:
                departures = get_departures(limit=limit)
                train_departures = [d for d in departures if d['mode'] == train_type]
                limit += 10  # Increase the limit to fetch more departures if no train found

            if train_departures:
                embed = discord.Embed(color=discord.Colour.blue(), title=f"Next {train_type} Passages", description="")
                for departure in train_departures[:10]:
                    stop_time = departure["departure_time"]
                    departure_time = f"{stop_time[9:11]}h{stop_time[11:13]}"
                    disruption_info = departure.get("disruption", {})
                    disruption_text = ""
                    if disruption_info:
                        disruption_text = f"\nDisruption: {disruption_info['severity']} - {disruption_info['cause']}\nMessages: {'; '.join(disruption_info['messages'])}"
                    embed.add_field(name=(departure['mode'] + " " + departure["train_number"]), value=f"Time: {departure_time}, Destination: {departure['destination']}{disruption_text}", inline=True)
                await interaction.response.send_message(embed=embed)
        
    elif train_type == None :
        if departures:
            embed = discord.Embed(color=discord.Colour.blue(), title="Next Passages", description="")
            for departure in departures[:10]:  # Limit to the next 10 departures
                stop_time = departure["departure_time"]
                departure_time = f"{stop_time[9:11]}h{stop_time[11:13]}"
                disruption_info = departure.get("disruption", {})
                disruption_text = ""
                if disruption_info:
                    disruption_text = f"{disruption_info['cause']}\nMessages: {'; '.join(disruption_info['messages'])}"
                embed.add_field(name=(departure['mode'] + " " + departure["train_number"]), value=f"Time: {departure_time}, Destination: {departure['destination']}{disruption_text}", inline=True)
            await interaction.response.send_message(embed=embed)
        else:
            await interaction.response.send_message("No upcoming passages found.", ephemeral=True)

@bot.tree.command(name="next_arrival", description="Display the next arrival based on the current time")
@commands.guild_only()
async def next_arrival(interaction: discord.Interaction, train_type: Optional[str] = None):
    arrivals = get_arrivals()
    limit = 10
    train_arrivals = []
    valid_train_type = ["TGV INOUI" , "TER" , "FLUO", "OUIGO"]

    if train_type:
        if train_type not in valid_train_type:
            await interaction.response.send_message("Invalid train type. Valid train types are: TGV INOUI, TER, FLUO, OUIGO", ephemeral=True)
            return
        else:
            while not train_arrivals:
                arrivals = get_arrivals(limit=limit)
                train_arrivals = [d for d in arrivals if d['mode'] == train_type]
                limit += 10

            if train_arrivals:
                embed = discord.Embed(color=discord.Colour.blue(), title=f"Next {train_type} Arrivals", description="")
                for arrival in train_arrivals[:10]:
                    stop_time = arrival["arrival_time"]
                    arrival_time = f"{stop_time[9:11]}h{stop_time[11:13]}"
                    disruption_info = arrival.get("disruption", {})
                    disruption_text = ""
                    if disruption_info:
                        disruption_text = f"{disruption_info['cause']}\nMessages: {'; '.join(disruption_info['messages'])}"
                    embed.add_field(name=(arrival['mode'] + " " + arrival["train_number"]), value=f"Time: {arrival_time}, Origin: {arrival['origin']}{disruption_text}", inline=True)
                await interaction.response.send_message(embed=embed)

    elif train_type == None:
        if arrivals:
            embed = discord.Embed(color=discord.Colour.blue(), title="Next Arrivals", description="")
            for arrival in arrivals[:10]:
                stop_time = arrival["arrival_time"]
                arrival_time = f"{stop_time[9:11]}h{stop_time[11:13]}"
                disruption_info = arrival.get("disruption", {})
                disruption_text = ""
                if disruption_info:
                    disruption_text = f"{disruption_info['cause']}\nMessages: {'; '.join(disruption_info['messages'])}"
                embed.add_field(name=(arrival['mode'] + " " + arrival["train_number"]), value=f"Time: {arrival_time}, Origin: {arrival['origin']}{disruption_text}", inline=True)
            await interaction.response.send_message(embed=embed)
        else:
            await interaction.response.send_message("No upcoming arrivals found.", ephemeral=True)


@bot.tree.command(name="sletto", description="Sletto someone.")
@commands.guild_only()
async def sletto(interaction: discord.Interaction, member: discord.Member):
    await interaction.response.send_message(f"{member.mention} has been Slettoed!")
    await member.channel.sendMessage("https://media1.tenor.com/m/l-hwSN4L9fUAAAAd/lenguita-creepy.gif")
    
@tasks.loop(seconds=60)
async def check_lines():
    now = datetime.now().strftime("%Hh%M")
    print(now)

    departures = get_departures()

    for departure in departures:
        departure_time = departure['departure_time']
        if departure_time != "Inconnu":
            formatted_time = f"{departure_time[9:11]}h{departure_time[11:13]}"
        else:
            formatted_time = "Inconnu"
        if formatted_time == now:
            channel = bot.get_channel(1072435035879260181)  # replace with your channel ID
            await channel.send(f"The {departure['mode']} {departure['train_name']} ({departure['train_number']}) will leave at {formatted_time} to {departure['destination']}!")

def get_departures(limit=10):
    current_time = datetime.now().strftime("%Y%m%dT%H%M%S")
    url = f"https://api.sncf.com/v1/coverage/sncf/stop_areas/{STOP_AREA_ID}/departures?datetime={current_time}&count={limit}"
    response = requests.get(url, auth=(API_KEY, ""))

    if response.status_code == 200:
        data = response.json()
        departures = data.get("departures", [])
        disruptions = data.get("disruptions", [])

        result = []
        for departure in departures:
            info = departure.get("display_informations", {})
            stop_time = departure.get("stop_date_time", {})
            disruption_info = get_disruption_info(departure, disruptions)

            result.append({
                "train_number": info.get("headsign", "Unknown"),
                "train_name": info.get("name", "Unknown"),
                "departure_time": stop_time.get("departure_date_time", "Unknown"),
                "destination": info.get("direction", "Unknown"),
                "mode": info.get("commercial_mode", "Unknown"),
                "disruption": disruption_info,
            })
        return result
    else:
        print(f"Error {response.status_code} while fetching data.")
        return []

def get_arrivals(limit=10):
    current_time = datetime.now().strftime("%Y%m%dT%H%M%S")
    url = f"https://api.sncf.com/v1/coverage/sncf/stop_areas/{STOP_AREA_ID}/arrivals?datetime={current_time}&count={limit}"
    response = requests.get(url, auth=(API_KEY, ""))

    if response.status_code == 200:
        data = response.json()
        arrivals = data.get("arrivals", [])
        disruptions = data.get("disruptions", [])

        result = []
        for arrival in arrivals:
            info = arrival.get("display_informations", {})
            stop_time = arrival.get("stop_date_time", {})
            disruption_info = get_disruption_info(arrival, disruptions)

            origin = arrival.get("route", {}).get("direction", {}).get("name", "Unknown")
            if origin == "Strasbourg (Strasbourg)":
                origin = arrival.get("stop_point", {}).get("stop_area", {}).get("name", "Unknown")

            result.append({
                "train_number": info.get("headsign", "Unknown"),
                "train_name": info.get("name", "Unknown"),
                "arrival_time": stop_time.get("arrival_date_time", "Unknown"),
                "origin": origin,  # Correctly display the origin
                "mode": info.get("commercial_mode", "Unknown"),
                "disruption": disruption_info,
            })
        return result
    else:
        print(f"Error {response.status_code} while fetching data.")
        return []

def get_disruption_info(departure, disruptions):
    for disruption in disruptions:
        for impacted_object in disruption.get("impacted_objects", []):
            impacted_id = impacted_object["pt_object"]["id"].split(":")[-3]
            print(impacted_id)
            departure_id = departure.get("display_informations", {}).get("headsign", "Unknown")
            print(departure_id)
            if impacted_id == departure.get("display_informations", {}).get("headsign", "Unknown"):
                return {
                    "cause": disruption.get("cause", "Unknown"),
                    "severity": disruption.get("severity", {}).get("effect", "Unknown"),
                    "messages": [msg["text"] for msg in disruption.get("messages", [])],
                }
    return None


TOKEN2 = ""

bot.run(TOKEN2)
