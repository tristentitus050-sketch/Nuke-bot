import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="?", intents=intents)

@bot.command()
@commands.guild_only()
async def raid(ctx):
    if ctx.author.id != ctx.guild.owner_id:
        return
    for channel in ctx.guild.channels:
        print(channel.id, channel.name)  # backup of old names
        await channel.edit(name="LoL")
    await ctx.send("Done 🤣")

bot.run("YOUR_BOT_TOKEN")
