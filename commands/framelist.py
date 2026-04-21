import json
from typing import Any

import discord
from discord import ui
from utils import api

from commands.command import Command

class FrameListContainer(discord.ui.Container):
    text = ui.TextDisplay("just go to the website i'm not telling you")
    row = ui.Section(ui.TextDisplay("-# psst... here it is: "), accessory= ui.Button( # type: ignore[assignment]
        label="Frame List",
        style= discord.ButtonStyle.link,
        url="https://fuuka.gg/explorer/cosmetics/frames"
    ))  


class FrameListLayout(discord.ui.LayoutView):
    container = FrameListContainer(accent_color=discord.Color.blurple())

class FrameListCommand(Command):
    def __init__(self, bot: discord.Client):
        super().__init__(bot)
        self.command = "framelist"

    async def run(self, msg: discord.Message, args: list[str]):
        await msg.reply(view=FrameListLayout())