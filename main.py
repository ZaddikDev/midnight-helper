import os
import time
import traceback

import discord
from dotenv import load_dotenv

from commands.command import Command
from commands.preview_frame import PreviewFrameCommand
from commands.framelist import FrameListCommand
from commands.perfect import PerfectCommand
from commands.preview_glow import PreviewGlowCommand
from utils.api import RateLimitError

BOT_PREFIX = "f"

registered_commands: dict[str, Command] = {}
cooldowns: dict[int, float] = {}
last_notice: dict[int, float] = {}

def register_command(command: Command):
    registered_commands[command.command.lower()] = command

class FuukaFinderClient(discord.Client):
    async def on_ready(self):
        print(f"Logged in as {self.user}")
        register_command(PreviewFrameCommand(self))
        register_command(FrameListCommand(self))
        register_command(PerfectCommand(self))
        register_command(PreviewGlowCommand(self))

        actv = discord.CustomActivity(name="Previewing cards!")
        await self.change_presence(activity=actv)

    async def on_message(self, message: discord.Message):
        if message.guild is None:
            return
        
        if not message.content.lower().startswith(BOT_PREFIX):
            return

        args = message.content[len(BOT_PREFIX):].split(" ")
        command_str = args.pop(0).lower()
        command = registered_commands.get(command_str)
        if command is None:
            return
        
        cooldown = cooldowns.get(message.author.id, 0)
        cur_time = time.time()

        COOLDOWN = 7.5

        offset = cur_time - cooldown
        if offset <= COOLDOWN:
            if last_notice.get(message.author.id, 0) != cooldown:
                last_notice[message.author.id] = cooldown
                await message.reply(f"You're on cooldown! Please wait **{(COOLDOWN - offset):.2}**s to do commands again")
            return
        
        cooldowns[message.author.id] = cur_time
        
        try:
            await command.run(message, args)
        except RateLimitError:
            await message.reply("Midnight Helper is handling too much traffic and Fuuka is limiting requests! Please wait a couple of minutes.")
        except:
            print(traceback.format_exc())
            try:
                await message.reply("An internal error ocurred while running this command")
            except:
                pass


intents = discord.Intents.default()
intents.message_content = True

client = FuukaFinderClient(intents=intents)

if __name__ == "__main__":
    load_dotenv()
    client.run(os.getenv("BOT_TOKEN", "no token"))