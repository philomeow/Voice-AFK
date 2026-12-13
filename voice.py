import discord

intents = discord.Intents.default()
intents.guilds = True
intents.voice_states = True

client = discord.Client(intents=intents)

CHANNEL_ID = 1563358354624090144

@client.event
async def on_ready():
    for guild in client.guilds:
        channel = guild.get_channel(CHANNEL_ID)
        if channel and isinstance(channel, discord.VoiceChannel):
            if guild.voice_client is None:
                await channel.connect()

@client.event
async def on_voice_state_update(member, before, after):
    if member.id == client.user.id and before.channel is not None and after.channel is None:
        guild = before.channel.guild
        channel = guild.get_channel(CHANNEL_ID)
        if channel and isinstance(channel, discord.VoiceChannel):
            await channel.connect()

client.run("YOUR_BOT_TOKEN")