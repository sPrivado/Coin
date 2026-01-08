import discord
import random
import os
from discord.ext import commands
from flask import Flask
from threading import Thread

# --- CONFIGURACIÓN DE FLASK (Para mantener el bot vivo) ---
app = Flask('')

@app.route('/')
def home():
    return "Bot is alive!"

def run():
    app.run(host='0.0.0.0', port=8080)

def keep_alive():
    t = Thread(target=run)
    t.start()
# ---------------------------------------------------------

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}!")

@bot.command()
async def coin(ctx):
    result = random.choice(["Heads", "Tails"])
    emoji = "🪙" if result == "Heads" else "🎉"
    await ctx.send(f"{emoji} **The coin flip says: {result}!**")

# Iniciamos el servidor web y luego el bot
keep_alive()
bot.run(os.getenv('DISCORD_TOKEN'))
