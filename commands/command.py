import discord

class Command():
    def __init__(self, bot: discord.Client):
        self.bot = bot
        self.command = ""

    async def run(self, msg: discord.Message, args: list[str]):
        pass