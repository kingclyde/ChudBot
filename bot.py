import discord
from discord.ext import tasks
import random

TOKEN = "MTUwMjE4Mjk1OTcwNzU5MDgzNg.Ga7cax.fRLpJWKT6Iok7WTaIGNRICu85ktzkpM5q4NUQk"
CHANNEL_ID = 1482568928038228012

messages = [
    "I Love Hazbin Hotel.",
    "Time to Goon.",
    "My aura is green.",
    "I love this server UwU.",
    "I LOVE Larping",
    "I love @Daddy Srizzle 's Veiny Dih"
]

intents = discord.Intents.default()
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"Logged in as {client.user}")
    send_message.start()

@tasks.loop(minutes=10)
async def send_message():
    channel = client.get_channel(CHANNEL_ID)

    if channel:
        await channel.send(random.choice(messages))

client.run(TOKEN)