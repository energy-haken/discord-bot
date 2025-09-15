import discord
import math
from discord.ext import commands
from .utilities import convert_to_base

def setup(bot):
    @bot.tree.command(name="addition", description="(x y ... more , *add the number you enter with the next one*)")
    async def addition(interaction: discord.Interaction, arr: str):
        numbers = list(map(int, arr.split()))
        result = sum(numbers)
        await interaction.response.send_message(f"Resultat = {result}")

    @bot.tree.command(name="soustraction", description="(x y ... more , *remove the number you enter with the next one*)")
    async def soustraction(interaction: discord.Interaction, arr: str):
        numbers = list(map(int, arr.split()))
        result = numbers[0] - sum(numbers[1:])
        await interaction.response.send_message(f"Resultat = {result}")

    @bot.tree.command(name="multiplication", description="(x y ... more, *multiply the number you enter with the next one*)")
    async def multiplication(interaction: discord.Interaction, arr: str):
        numbers = list(map(int, arr.split()))
        result = math.prod(numbers)
        await interaction.response.send_message(f"Resultat = {result}")

    @bot.tree.command(name="division", description="(x y ... more , *divise the number you enter with the next one*)")
    async def division(interaction: discord.Interaction, arr: str):
        numbers = list(map(int, arr.split()))
        result = numbers[0]
        for i in numbers[1:]:
            result /= i
        await interaction.response.send_message(f"Resultat = {result}")

    @bot.tree.command(name="base2", description="(A number in Base10 , *convert from base10 to base2*)")
    async def base2(interaction: discord.Interaction, x: int):
        result = bin(x)
        await interaction.response.send_message(f"Resultat {x} en base2= {result}")

    @bot.tree.command(name="base10", description="(A number in Base2, *convert from base2 to base10*)")
    async def base10(interaction: discord.Interaction, x: str):
        result = int(x, 2)
        await interaction.response.send_message(f"Resultat {x} en base10= {result}")

    @bot.tree.command(name="convert", description="(x y , *x = the base you want, y = the number you want to convert*)")
    async def convert(interaction: discord.Interaction, base: int, nombre: int):
        result = convert_to_base(nombre, base)
        await interaction.response.send_message(f"Resultat {nombre} en base{base}= {result}")
