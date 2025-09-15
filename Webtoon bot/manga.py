import discord
import json
import re
import requests
import asyncio
import aiohttp
from bs4 import BeautifulSoup

TOKEN = ''
GUILD_ID = ''  # Remplace avec l’ID de ton serveur
MANGAS_FILE = 'mangas.json'
CHECK_INTERVAL = 300 

# Liste des domaines à supporter
MANGA_DOMAINS = [
    "paragonscans.com",
    "kunmanga.com",
    "manhwaclan.com",
    "manhuafast.net"
]

LINK_REGEX = re.compile(
    r"https://("
    + "|".join(re.escape(domain) for domain in MANGA_DOMAINS)
    + r")/manga[x]?/([a-zA-Z0-9\-_]+)/?",
    re.IGNORECASE
)

LINK_CHAP_REGEX = re.compile(
    r"https://("
    + "|".join(re.escape(domain) for domain in MANGA_DOMAINS)
    + r")/manga[x]?/([a-zA-Z0-9\-_]+)/?(?:chapter-(\d{1,4})/?)?",
    re.IGNORECASE
)

# Regex simple pour chapitres, format # 50 ou #50
CHAP_REGEX = re.compile(r"#\s*(\d{1,4})")

intents = discord.Intents.default()
intents.guilds = True
intents.messages = True
intents.message_content = True  # Très important pour lire le contenu des messages

client = discord.Client(intents=intents)


intents = discord.Intents.default()


def load_mangas():
    with open(MANGAS_FILE, 'r') as f:
        return json.load(f)

def save_mangas(mangas):
    with open(MANGAS_FILE, 'w') as f:
        json.dump(mangas, f, indent=2)

semaphore = asyncio.Semaphore(10)  # max 10 vérifications simultanées

async def is_chapter_available_async(session, base_url, chapter_num):
    chapter_url = f"{base_url}/chapter-{chapter_num}"
    async with semaphore:
        try:
            headers = {
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
            }

            timeout = aiohttp.ClientTimeout(total=10)  # max 10s

            async with session.get(base_url, headers=headers, timeout=timeout) as index_resp:
                async with session.get(chapter_url, headers=headers, timeout=timeout) as chap_resp:
                    if chap_resp.status != 200:
                        return False

                    index_html = await index_resp.text()
                    chapter_html = await chap_resp.text()

                    index_title = BeautifulSoup(index_html, "html.parser").title.string.strip()
                    chapter_title = BeautifulSoup(chapter_html, "html.parser").title.string.strip()

                    return index_title != chapter_title

        except Exception as e:
            print(f"⚠️ Erreur réseau sur {base_url}: {e}")
            return False

async def get_latest_chapter_async(session, base_url):
    async with semaphore:
        try:
            headers = {
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
            }
            timeout = aiohttp.ClientTimeout(total=10)

            async with session.get(base_url, headers=headers, timeout=timeout) as resp:
                if resp.status != 200:
                    return None

                html = await resp.text()
                soup = BeautifulSoup(html, "html.parser")

                # Cherche le premier chapitre dans la liste
                latest_chap_tag = soup.select_one('ul.main.version-chap li.wp-manga-chapter a')

                if not latest_chap_tag:
                    return None

                match = re.search(r'chapter-(\d{1,4})', latest_chap_tag['href'])
                if match:
                    return int(match.group(1))

                return None

        except Exception as e:
            print(f"⚠️ Erreur pendant get_latest_chapter_async sur {base_url}: {e}")
            return None
        
async def check_mangas_loop():
    await client.wait_until_ready()
    while not client.is_closed():
        await run_check_once()
        await asyncio.sleep(CHECK_INTERVAL)

async def run_check_once():
    print("🚀 Vérification des mangas...")
    try:
        mangas = load_mangas()
        updated = False

        async with aiohttp.ClientSession() as session:
            for manga in mangas:
                base_url = manga['url'].rstrip('/')
                latest_chap = await get_latest_chapter_async(session, base_url)

                if latest_chap is None:
                    print(f"❌ Aucun chapitre trouvé pour {base_url}")
                    continue

                if manga.get("pending_chapter") == latest_chap:
                    print(f"⏳ Chapitre déjà proposé pour {base_url}")
                    continue

                if latest_chap > manga["current_chapter"]:
                    channel = client.get_channel(manga["channel_id"])
                    if channel:
                        msg = await channel.send(
                            f"📢 Nouveau chapitre détecté : [Chapitre {latest_chap}]({base_url}/chapter-{latest_chap})\n"
                            f"✅ Réagis avec ✅ si tu l’as lu.\n"
                            f"❌ Réagis avec ❌ si le chapitre est invalide."
                        )
                        await msg.add_reaction("✅")
                        await msg.add_reaction("❌")
                        manga["pending_message_id"] = msg.id
                        manga["pending_chapter"] = latest_chap
                        updated = True
                        print(f"✅ Nouveau chapitre pour {base_url} : {latest_chap}")
                else:
                    print(f"📉 Rien de neuf pour {base_url} (dernier : {latest_chap})")

        if updated:
            save_mangas(mangas)

    except Exception as e:
        print(f"🔥 Erreur dans run_check_once: {e}")


@client.event
async def on_ready():
    print(f"🤖 Connecté : {client.user}")
    client.loop.create_task(check_mangas_loop())




@client.event
async def scrap_mangas():
    print("🔍 Démarrage du scraping des mangas...")
    guild = client.get_guild(GUILD_ID)
    if not guild:
        print(f"❌ Serveur avec ID {GUILD_ID} introuvable.")
        await client.close()
        return

    found_mangas = []

    for channel in guild.text_channels:
        print(f"\n🔍 Scan de : {channel.name}")

        try:
            link = None
            chapter = None

            async for msg in channel.history(limit=20, oldest_first=True):
                # Try to find a manga link
                link_match = LINK_REGEX.search(msg.content)
                if link_match and not link:
                    domain, slug = link_match.groups()
                    link = f"https://{domain}/manga/{slug}".rstrip('/')

                # Try to find a chapter number
                chap_match = CHAP_REGEX.search(msg.content)
                if chap_match and not chapter:
                    chapter = int(chap_match.group(1))

                # If both found, break early
                if link and chapter:
                    break

            if link:
                print(f"✅ Manga détecté : {link} - Chapitre {chapter if chapter else 'inconnu'}")
                found_mangas.append({
                    "url": link,
                    "channel_id": channel.id,
                    "current_chapter": chapter if chapter else 0  # 0 if not found
                })
            else:
                print("❌ Aucun lien manga détecté dans ce salon.")

        except discord.Forbidden:
            print("🚫 Pas accès à ce salon, on skip.")
        except Exception as e:
            print(f"⚠️ Erreur dans {channel.name}: {e}")

    # Sauvegarde dans le fichier JSON
    with open(MANGAS_FILE, 'w', encoding='utf-8') as f:
        json.dump(found_mangas, f, indent=2, ensure_ascii=False)

    print(f"\n✅ Scraping terminé. {len(found_mangas)} mangas détectés.")
@client.event
async def on_raw_reaction_add(payload):
    if payload.emoji.name not in ['✅', '❌']:
        return

    channel = client.get_channel(payload.channel_id)
    if not channel:
        return

    try:
        message = await channel.fetch_message(payload.message_id)
    except discord.NotFound:
        print("❌ Message non trouvé.")
        return
    except discord.Forbidden:
        print("🚫 Permission refusée pour accéder au message.")
        return

    mangas = load_mangas()
    for manga in mangas:
        if manga.get('pending_message_id') == payload.message_id:
            if payload.emoji.name == '✅':
                manga['current_chapter'] = manga['pending_chapter']
                print(f"✅ Chapitre confirmé et mis à jour pour {manga['url']}")
            elif payload.emoji.name == '❌':
                print(f"❌ Faux positif rejeté pour {manga['url']}")

            # Nettoyage
            manga.pop('pending_message_id', None)
            manga.pop('pending_chapter', None)

            try:
                await message.delete()
            except discord.Forbidden:
                print("🚫 Impossible de supprimer le message (permissions ?)")
            except Exception as e:
                print(f"⚠️ Erreur en supprimant le message : {e}")

            break

    save_mangas(mangas)

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if message.content.startswith('!scrap'):
        await scrap_mangas()
        await message.channel.send("🔄 Scraping des mangas lancé !")
    elif message.content.startswith('!check'):
        await run_check_once()
        await message.channel.send("✅ Vérification manuelle terminée !")


client.run(TOKEN)