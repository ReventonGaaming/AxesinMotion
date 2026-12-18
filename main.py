import os
import random
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler
import discord
from discord.ext import commands
from discord import app_commands

# ==========================================
# 1. MINI SERVEUR WEB (Pour Render 24/7)
# ==========================================
class SimpleHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/plain")
        self.end_headers()
        self.wfile.write(b"AxesInMotion Bot is alive!")

def run_server():
    port = int(os.environ.get("PORT", 10000))
    server = HTTPServer(("0.0.0.0", port), SimpleHandler)
    server.serve_forever()

threading.Thread(target=run_server, daemon=True).start()

# ==========================================
# 2. CONFIGURATION DU BOT DISCORD
# ==========================================
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    # Synchronisation des commandes slash sur Discord
    try:
        synced = await bot.tree.sync()
        print(f"Commandes slash synchronisées : {len(synced)}")
    except Exception as e:
        print(f"Erreur de synchronisation : {e}")
    print(f'Connecté en tant que {bot.user.name} !')

# ================================================
# 3. GESTION DES MESSAGES AUTOMATIQUES ET DICTIONNAIRE
# ================================================

@bot.event
async def on_message(message):
    # Ignorer les messages envoyés par le bot lui-même
    if message.author == bot.user:
        return

    contenu_texte = message.content.lower()

    # Le bot réagit s'il est mentionné
    is_mentioned = bot.user in message.mentions

    if is_mentioned:
        reponse = None

        if "capital of albania" in contenu_texte:
            reponse = "tirana!"
        elif "capital of germany" in contenu_texte:
            reponse = "berlin!"
        elif "capital of italia" in contenu_texte:
            reponse = "roma!"
        elif "capital of england" in contenu_texte:
            reponse = "london!"
        elif "capital of belgium" in contenu_texte:
            reponse = "brussels!"
        elif "capital of spain" in contenu_texte:
            reponse = "madrid!"
        elif "capital of france" in contenu_texte:
            reponse = "paris!"
        elif "capital of algeria" in contenu_texte:
            reponse = "algiers!"
        elif "capital of cameroon" in contenu_texte:
            reponse = "yaounde!"
        elif "capital of egypt" in contenu_texte:
            reponse = "cairo!"
        elif "capital of morocco" in contenu_texte:
            reponse = "rabat!"
        elif "capital of senegal" in contenu_texte:
            reponse = "dakar!"
        elif "capital of canada" in contenu_texte:
            reponse = "ottawa!"
        elif "capital of philippines" in contenu_texte:
            reponse = "manila!"
        elif "capital of china" in contenu_texte:
            reponse = "beijing!"
        elif "capital of india" in contenu_texte:
            reponse = "new delhi!"
        elif "capital of japan" in contenu_texte:
            reponse = "tokyo!"
        elif "capital of thailand" in contenu_texte:
            reponse = "bangkok!"
        elif "capital of vietnam" in contenu_texte:
            reponse = "hanoi!"
        elif "capital of australia" in contenu_texte:
            reponse = "canberra!"
        elif "capital of fiji" in contenu_texte:
            reponse = "suva!"
        elif "capital of new zealand" in contenu_texte:
            reponse = "wellington!"
        elif "capital of papua new guinea" in contenu_texte:
            reponse = "port moresby!"
        elif "capital of vanuatu" in contenu_texte:
            reponse = "port-vila!"
        elif "capital of south africa" in contenu_texte:
            reponse = "pretoria!"
        elif "capital of ivory coast" in contenu_texte:
            reponse = "yamoussoukro!"
        elif "capital of madagascar" in contenu_texte:
            reponse = "antananarivo!"
        elif "capital of nigeria" in contenu_texte:
            reponse = "abuja!"
        elif "capital of tunisia" in contenu_texte:
            reponse = "tunis!"
        elif "i need something" in contenu_texte:
            reponse = "tell me 🪎"
        elif any(phrase in contenu_texte for phrase in ["how are you", "how r you", "how r u"]):
            reponse = random.choice(["good, i'm happy cause ecds hit 1b downloads recently","felling good, my team is so peak 😏", "sure, i feel good 🤝", "good👌"])
        elif any(phrase in contenu_texte for phrase in ["what game you like the most", "what's your favorite game"]):
            reponse = random.choice(["ecds, that's so peak!", "extreme car driving simulator, for sure!"])
        elif any(phrase in contenu_texte for phrase in ["what do you think about multi-verse driving simulator","do you like multi-verse driving simulator","do you like mvds", "what do you think about mvds"]):
            reponse = random.choice(["huhhh, yeah i i like it", "bro never heard that game", "bro mvds is my bessst friend"]) 
        elif any(phrase in contenu_texte for phrase in ["what is ecds", "what's ecds"]):
            reponse = random.choice(["the best game 4ever 😏", "a car game, better than all the others xD (even mvds)"])
        elif any(phrase in contenu_texte for phrase in ["how much downloads is ecds", "downloads ecds"]):
            reponse = "1 billon 🔥"
        elif any(phrase in contenu_texte for phrase in ["why your name is like that", "your name is so weird"]):
            reponse = "that's the best name, that's it 😏"
        elif any(phrase in contenu_texte for phrase in ["really", "for real", "is that real", "are you serious"]):  
            reponse = random.choice(["yeah🤌", "oh yeah 🔥", "yes brother"])
        elif any(phrase in contenu_texte for phrase in ["ok", "okay"]):
            reponse = random.choice(["🙃", "👀", "👍"])
        elif any(phrase in contenu_texte for phrase in ["huhh", "what wdym"]):
            reponse = random.choice(["hehe", "jk", "🤌"])
        elif any(phrase in contenu_texte for phrase in ["8.0 out ?", "new ecds update"]):
            reponse = random.choice(["later, but peak update will coming 😏", "i just can tell you the update will be peak!"])
        elif any(phrase in contenu_texte for phrase in ["are you the creator of ecds", "is that the creator of ecds acc", "are you axesinmotion", "you created ecds"]):
            reponse = random.choice(["i'm not the real axesinmotion, but the best bot version of him!", "dude, i'm AxesinMotionxD, the best bot forever XD"])
        elif any(phrase in contenu_texte for phrase in ["yo!", "yoo"]):
            reponse = random.choice(["yoo", "hi, what's up ?", "hey!"])
        elif "yes" in contenu_texte:
            reponse = random.choice(["w", "ok", "okay"])
        elif any(phrase in contenu_texte for phrase in ["nope", "noo"]):
            reponse = random.choice(["k", "😶", "L"])
        elif any(phrase in contenu_texte for phrase in ["hello", "hey"]):
            reponse = random.choice(["helloo", "yo", "hey!"])
        elif "lagaxesinmotion4" in contenu_texte :
            reponse = "eeee_laaaaagg!!🐢🐢!!-------eEeE🐢EE"
        elif any(phrase in contenu_texte for phrase in ["lol", "lmao", "lmfao"]):
            reponse = random.choice(["hehe", "😎"])
        elif "capital of axesinmotion" in contenu_texte:
            reponse = "me!"
        elif any(phrase in contenu_texte for phrase in ["thx", "thanks", "ty"]):
            reponse = "👍"
        elif "i'm bored" in contenu_texte:
            reponse = "so let's chat!"
        elif "how is extreme car driving simulator" in contenu_texte:
            reponse = "really cool, and reached 1b downloads recently!"
        elif "is it good to get mods" in contenu_texte:
            reponse = "they made my games excellent, so yeah"
        elif "wow" in contenu_texte:
            reponse = "hehe"
        elif "???" in contenu_texte:
            reponse = ".edit : ???"
        elif "capital of ecds" in contenu_texte:
            reponse = "axesinmotion 😏"
        elif "bro" in contenu_texte:
            reponse = random.choice(["what", "wha"])
        elif any(phrase in contenu_texte for phrase in ["hi!", "hai!"]):
            reponse = random.choice(["hi👋", "hii"])
        elif "of course" in contenu_texte:
            reponse = random.choice(["yay 👏", "okay!"])
        elif "idk" in contenu_texte:
            reponse = random.choice(["hummm, ok.. do you know axesinmotion team is real peak?", "oh.. do you know the capital of france is paris?"])
        elif "ragebait" in contenu_texte:
            reponse = "I'M NOT RAGEBAIT !! i am kind"
        elif any(phrase in contenu_texte for phrase in ["stfu", "shut up"]):
            reponse = random.choice(["dude... you're so ragebait lol", "@lv10 damn, my dog is talking.. i'll give him some kibbles.."])
        elif any(phrase in contenu_texte for phrase in ["oh my god, oh my goo"]):
            reponse = random.choice(["don't be surprised, ecds fan 😏", "lol", "jk"])
        elif any(phrase in contenu_texte for phrase in ["six-seven", "sixseven", "67"]):
            reponse = random.choice(["lol wdym", "@lv5 guys i saw the 67 guy !"])
        elif "son" in contenu_texte:
            reponse = random.choice(["i think that deserves a thunderous round of applause", "what a dad"])
        elif any(phrase in contenu_texte for phrase in ["wsp", "what's up"]):
            reponse = random.choice(["goood! and you wsp ?", "bro i'm feeling so good, ecds hit 1b recently, that's freaking crazy!", "what + s + up = what's up. wth"])
        elif any(phrase in contenu_texte for phrase in ["hru", "uru ?"]):
            reponse = random.choice(["???", "bro what ??"])
        elif any(phrase in contenu_texte for phrase in ["bruh", "bru"]):
            reponse = "bruh"
        elif "what ?" in contenu_texte:
            reponse = random.choice(["bro asking a question", "titi kaka"])
        elif any(phrase in contenu_texte for phrase in ["you're dumb", "you're so dumb", "you dumb", "u dumb", "you're stupid", "you're so stupid", "you stupid", "u stupid"]):
            reponse = random.choice(["ok son", "@lv5 guys i saw the more clever guy on the server !"])
        elif any(phrase in contenu_texte for phrase in ["goldenages", "golden ages"]):
            reponse = random.choice(["wdym ? you mean the server who thinks their games are peak?", "i never heard that on my entire bot life"])
        elif "you lying" in contenu_texte:
            reponse = "no"
        elif "let's chat" in contenu_texte:
            reponse = "yes, let's chat. what you have to talk?"
        elif "fah" in contenu_texte:
            reponse = "."
        elif "eee" in contenu_texte:
            reponse = ":EEE:"
        elif "i don't think" in contenu_texte:
            reponse = random.choice(["a", "ok.. rn do you have any chat subjects, for talk..?"])
        elif "maybe" in contenu_texte:
            reponse = random.choice(["cool", "okok"])
        elif any(phrase in contenu_texte for phrase in ["stop", "stooop", "stooooop"]):
            reponse = random.choice(["ok, let's stop", "the most difficult in a life is to stop talking, even for me 🏆"])
        elif any(phrase in contenu_texte for phrase in ["dang", "damn"]):
            reponse = random.choice(["🤣🥹", "*oh yeah*"])
        elif "edit" in contenu_texte:
            reponse = random.choice([".edit 😭..😭🐢🐢//../🐢🥹.🤣🤣🥹./🥹☺️🫡??..😝🫡.😝🤨.😝/🤨🏆...🏆🪏🤔👀", ".edit 🤞!//🤔..😉.🗿+?😉.//🗿🗿😘🥺//😘🤨🤬/0.👿🤡💩?!🐢.🐢🪏😉.☮️🔥", ".edit/🤣🤨..🤨👿/.☺️?'😵..🤠/🫩😥💓-./?♥️🎊//🧐..🫣🏆/🏆??😵😉.👿.🤠"])
              
        else:
            # Réponse par défaut
            reponse = random.choice(["do you want to talking ?", "did you pinged me ?", "Hey 👋", "did someone pinged me ?"])

        if reponse:
            await message.channel.send(reponse)

    await bot.process_commands(message)

# ==========================================
# 4. COMMANDES SLASH
# ==========================================
    
@bot.tree.command(name="ping", description="Check the bot latency")
async def ping(interaction: discord.Interaction):
    latency = round(bot.latency * 1000)
    await interaction.response.send_message(f"pong ! gateway latency : {latency} ms.")

@bot.tree.command(name="bruh", description="Says bruh for edit")
async def bruh_cmd(interaction: discord.Interaction):
    await interaction.response.send_message(".edit bruh")
    
@bot.tree.command(name="greeting", description="Say hi to the bot")
async def greeting_cmd(interaction: discord.Interaction):
    await interaction.response.send_message("hi, i'm axesinmotionxD, let's chat!")
    
@bot.tree.command(name="mvds", description="Displays what the bot thinks of the game mvds")
async def mvds_cmd(interaction: discord.Interaction):
    await interaction.response.send_message("mvds ? Humm i think it's a pretty good game, but ecds is 1b downloads, so that game is cook xD")
    
@bot.tree.command(name="axesinmotion", description="Displays what is axesinmotion, according to him")
async def axesinmotion_cmd(interaction: discord.Interaction):
    await interaction.response.send_message("is the best game enterprise, the youtuber vicky lol gaming is famous because of it, and is known throughout the entire world 🗿!")

@bot.tree.command(name="ragebait", description="Displays if the bot is ragebait")
async def ragebait_cmd(interaction: discord.Interaction):
    await interaction.response.send_message("no, i'm not ! I'm a kind bot, i know this is what you meant 🫵")

@bot.tree.command(name="newgamesoon", description="Displays what game axesinmotion will realease")
async def newgamesoon_cmd(interaction:discord.Interaction):
    await interaction.response.send_message("here is the game name 🤫 : ||never gonna give you up||")

# ==========================================
# 5. LANCEMENT DU BOT
# ==========================================

# Récupération sécurisée du token via les variables d'environnement
import os

TOKEN = os.getenv("DISCORD_TOKEN")
bot.run(TOKEN)
