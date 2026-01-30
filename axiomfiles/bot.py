import discord
from discord.ext import commands
import os 
import asyncio
import sys
import subprocess

intents = discord.Intents.default()
intents.message_content  = True

token = "MTQ2NTgxMzgyMzA1MDIxOTc2Mg.GBsLTx.o9tlZHVY71vgo0YBT4sefX6JC6VGCX3l3QFlig"

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"logged in as: AxiomBot {bot.user}")

@bot.event
async def on_voice_state_update(member, before, after):
    vc = discord.utils.get(bot.voice_clients, guild=member.guild)

    if vc is None:
        return

    if after.channel == vc.channel and before.channel != after.channel:
        if not vc.is_playing():
            vc.play(discord.FFmpegPCMAudio("sounds/seeit.mp3"))


@bot.command()
async def jvc(ctx):
    if ctx.author.voice is None:
        await ctx.send("No because you are not in a vc")
        return

    channel = ctx.author.voice.channel
    if ctx.voice_client is None:
     await channel.connect()
     await ctx.send(f"Fine I will join **{channel}**")
    else:
        await ctx.send("I am in a vc already **{channel}**")

@bot.command()
async def lvc(ctx):
    if ctx.voice_client is None:
        await ctx.send("I am not in a vc ")
        return

    await ctx.voice_client.disconnect()
    await ctx.send("Finally i get to leave")

@bot.command()
async def speak(ctx, filename: str):
    if ctx.voice_client is None:
        await ctx.send("I am not in a vc used !jvc to have me join a vc and !lvc to leave")
        return

    path = f"sounds/{filename}"

    if not os.path.exists(path):
        await ctx.send("audio file not found")
        return

    if ctx.voice_client.is_playing():
        await ctx.send("im speacking you DF")
        return

    source = discord.FFmpegPCMAudio(path)
    ctx.voice_client.play(source)

    await ctx.send(f"Fine i will play **{filename}**")

@bot.command()
async def stop(ctx):
    if ctx.voice_client and ctx.voice_client.is_playing():
        ctx.voice_client.stop()
        await ctx.send("ok finally i get to rest")
    else:
        await ctx.send("im not playing anything DF")

@bot.command()
async def say(ctx, *, text):
    if ctx.voice_client is None:
        await ctx.send("only if you join the vc")
        return

    await ctx.send("thinking")

    loop = asyncio.get_running_loop()

    await loop.run_in_executor(
        None,
        lambda: subprocess.run(
            [sys.executable, "voice_ai.py", text],
            capture_output=True,
            text=True
        )
    )

    print("STDOUT:", result.stdout)
    print("STDERR:", result.stderr)

    if result.returncode != 0:
        await ctx.send("i can not talk")
        return

    ctx.voice_client.play(discord.FFmpegPCMAudio("output.wav"))

    await ctx.send("speaking")

#debugging
@bot.command()
async def debug(ctx):
    await ctx.send("Bot on @Sams")


bot.run(token)
