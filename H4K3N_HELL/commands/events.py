import discord
import random
from discord.ext import commands
from . import utilities
from .utilities import Haken, Alex, LogBot, H4KEN
from commands.xp_commands import xp_for_level, xp_to_level, xp_needed_for_next_level, save_xp, ROLE_REWARDS




def setup(bot):
    @bot.event
    async def on_message(message):
        if message.author == bot.user or message.author.bot:
           return


        channel = bot.get_channel(1339160549409427496)
        if message.channel == channel:
            print(message)
            await message.author.ban(reason="SPAMBOT")
            message.delete()

        # startswith checks
        if message.content.lower().startswith('cheh'):
            await message.channel.send("https://i.imgur.com/pi9aS7c.mp4")
            await message.delete()

        if message.content.lower().startswith('doubt') or message.content.lower().startswith('doute'):
            doubtgif = ["https://media.tenor.com/0KEvxoQb5a4AAAAC/doubt-press-x.gif", "https://media.tenor.com/i1OHJS_SWOgAAAAd/swag-nope.gif"]
            await message.channel.send(random.choice(doubtgif))
            await message.delete()

        if message.content.lower().startswith("dm moi"):
            await message.author.send('👋')

        if message.content.startswith('$regles'):
            await message.channel.send('```-Aucun contenu pornographique, NSFW, harcélement, racisme, haineux, sexisme, discussions politique/religieuses/sexuelle, ... \n -Pas de spam, messages excessifs, de pavés, ... \n -Les modérateurs se réservent le droit de supprimer tout message. \n -Pas de publicité sans permission \n -Pas de hors-sujet (utilisez le bon channel) ```')

        if message.content.lower().startswith('tg'):
            await message.channel.send('Parle mieux')

        if message.content.lower().startswith('mdr') or message.content.lower().endswith('mdr'):
            await message.channel.send('Haha')

        if message.content.lower().startswith('ah'):
            await message.channel.send('B !')

        if message.content.lower().startswith('j\'ai perdu'):
            await message.channel.send('j\'ai perdu au jeu :smile:')

        if message.content.lower().startswith('merci'):
            await message.channel.send('Derien !')

        if message.content.startswith('$bisou'):
            await message.channel.send(':kissing_heart:')

        if message.content.lower().startswith('ratio'):
            randomRatio = ["Gros Flop", "Flop", "Cheh", "te met un reverse, Ratio", "Un ratio, tu te prends pour qui ?"]
            numJoke = random.randint(0, len(randomRatio))
            await message.channel.send(randomRatio[numJoke])

        if message.content.startswith('oui') or message.content.startswith('Oui'):
            await message.channel.send('NON!')

        if message.content.startswith('non'):
            await message.channel.send("Tu as dit non")

        # endswith checks
        if message.content.lower().endswith('quoi'):
            randomFeur = [
                "feur", 
                "quoicoubeh", 
                "quoicoubaka", 
                "Nan je ferais pas la blague du feur",
                "de neuf, docteur ?"
            ]
            numFeur = random.randint(0, len(randomFeur) - 1)
            await message.channel.send(randomFeur[numFeur])

        if message.content.lower().endswith('feur'):
            await message.channel.send('ContreFeur!')

        if message.content.endswith('emoji'):
            randomEmoji = [
                ":smirk:", "UwU", "OwO", "^^", ":yawning_face:", "QwQ", 
                ":joy:", ":stuck_out_tongue_winking_eye:", ":sunglasses:", 
                ":rofl:", ":upside_down:", ":grin:", ":smiling_imp:", 
                ":sweat_smile:", ":thinking:", ":neutral_face:", ":zipper_mouth:", 
                ":grimacing:", ":exploding_head:", ":flushed:", ":roll_eyes:", 
                ":smiling_face_with_3_hearts:", ":wink:", ":scream:", ":ghost:", 
                ":face_with_monocle:", ":nerd:", ":partying_face:", ":clown:", 
                ":alien:", ":poop:", ":eyes:", ":wave:", ":sparkles:", 
                ":fire:", ":100:", ":pensive:", ":relieved:", ":pleading_face:", 
                ":cold_face:", ":hot_face:", ":skull:", ":sob:", ":skull_crossbones:", 
                ":face_vomiting:", ":drooling_face:", ":cowboy:", ":robot:", 
                ":woozy_face:", ":dizzy_face:", ":crazy_face:", ":star_struck:", 
                ":sleeping:", ":anguished:", ":face_with_hand_over_mouth:",

                # ASCII emojis
                "(¬‿¬)", "(͡° ͜ʖ ͡°)", "(ಠ_ಠ)", "(✿◠‿◠)", "(╯°□°）╯︵ ┻━┻", 
                "¯\\_(ツ)_/¯", "(•_•)", "(ಠ‿ಠ)", "(╥_╥)", "(ಥ﹏ಥ)", 
                "(¬_¬)", "(ʘ‿ʘ)", "(>‿◠)", "(✧ω✧)", "ʕ•ᴥ•ʔ", 
                "(づ｡◕‿‿◕｡)づ", "(ง'̀-'́)ง", "(*^_^*)", "(◕‿◕)", "٩(◕‿◕｡)۶", 
                "(☞ﾟヮﾟ)☞", "(ಠ益ಠ)", "ʕʘ‿ʘʔ", "(╯︵╰,)", "(ﾉ◕ヮ◕)ﾉ*:･ﾟ✧", 
                "⊂(◉‿◉)つ", "(ノಠ益ಠ)ノ彡┻━┻", "(°ロ°)☝", "(｡♥‿♥｡)", "(●´ω｀●)"
            ]
            numEmo = random.randint(0, len(randomEmoji) - 1)
            await message.channel.send(randomEmoji[numEmo])

        if message.content.lower().endswith('bruh'):
            await message.channel.send('-_-')

        # in message.content checks
        if 'nickel' in message.content.lower():
            await message.channel.send("<:trscontant:1156242973890203648>")

        if 'quoicoubeh' in message.content.lower() or 'quoicoubaka' in message.content.lower():
            randomQuoicou = ["Cringe", "Serieusement, tu te prend pour qui a dire ca ?", "TG", "Crève", "Retourne en primaire", "*died from cringe*"]
            numQuoicoubeh = random.randint(0, len(randomQuoicou))
            await message.channel.send(randomQuoicou[numQuoicoubeh])

        if Haken in message.content:
            await message.channel.send(' %s est mon créateur' % Haken)

        if LogBot in message.content:
            await message.channel.send(' c\'est moi ! -> %s' % LogBot)

        if H4KEN in message.content:
            await message.channel.send(' c\'est l\'autre moi (le gentil qui respecte vos demandes et qui ne vous repond pas H24) ! -> %s' % H4KEN)

        if Alex in message.content:
            await message.channel.send('Il dors ou il n\'a pas de co donc arrete de le mentionner')

        
        # Système XP
        if message.guild is not None and not message.author.bot:
            print(f"Message de {message.author} dans {message.guild.name}: {message.content}")
            import os, time, json
            XP_FILE = "xp.json"
            XP_COOLDOWN = 30
            MIN_XP = 5
            MAX_XP = 15
            if os.path.exists(XP_FILE):
                with open(XP_FILE, "r", encoding="utf-8") as f:
                    xp_data = json.load(f)
            else:
                xp_data = {}
            guild_id = str(message.guild.id)
            user_id = str(message.author.id)
            now = int(time.time())
            if guild_id not in xp_data:
                xp_data[guild_id] = {}
            if user_id not in xp_data[guild_id]:
                xp_data[guild_id][user_id] = {"xp": 0, "last": 0}
            last_gain = xp_data[guild_id][user_id].get("last", 0)
            if now - last_gain >= XP_COOLDOWN:
                gained = random.randint(MIN_XP, MAX_XP)
                old_xp = xp_data[guild_id][user_id]["xp"]
                xp_data[guild_id][user_id]["xp"] += gained
                xp_data[guild_id][user_id]["last"] = now
                old_level = xp_to_level(old_xp)
                new_level = xp_to_level(xp_data[guild_id][user_id]["xp"])
                if new_level > old_level:
                    try:
                        await message.author.send(
                            f"🎉 GG {message.author.mention}, tu es monté niveau **{new_level}** !"
                        )
                    except Exception:
                        pass
                    role_id = ROLE_REWARDS.get(new_level)
                    if role_id:
                        role = message.guild.get_role(role_id)
                        if role:
                            await message.author.add_roles(role, reason=f"Niveau {new_level} atteint")
                            try:
                                await message.author.send(
                                    f"👏 Félicitations ! Tu as atteint le niveau {new_level} et gagné le rôle **{role.name}** 🎉"
                                )
                            except Exception:
                                pass
                save_xp(xp_data)
        await bot.process_commands(message)