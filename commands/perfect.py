import json
from typing import Any

import discord
from discord import ui
from utils import api

from commands.command import Command

#_preview_row = discord.ui.ActionRow()

class PerfectContainer(discord.ui.Container):
    text = discord.ui.TextDisplay("### Card preview")
    gallery = discord.ui.MediaGallery(
        discord.MediaGalleryItem("attachment://hi.png")
    )
    #row = _preview_row  # type: ignore[assignment]

    #@_preview_row.button(label="Do a thing", style=discord.ButtonStyle.blurple)
    #async def do_thing(self, i: discord.Interaction, button: discord.ui.Button):
    #    await i.response.defer()


class PerfectLayout(discord.ui.LayoutView):
    container = PerfectContainer(accent_color=discord.Color.blurple())

class PerfectCommand(Command):
    def __init__(self, bot: discord.Client):
        super().__init__(bot)
        self.command = "truecolor"

    async def run(self, msg: discord.Message, args: list[str]):
        if len(args) < 1:
            await msg.reply("invalid arguments")
            return
        
        sent_msg = await msg.reply("<a:loading:1495130894673907842>")
        
        data = await api.fetch_prev_data(args[0])
        if data is None:
            await sent_msg.edit(content="error fetching card data")
            return
        
        data["true_color"] = True
        prev = await api.fetch_image(data)
        if prev is None:
            await sent_msg.edit(content="error fetching card image")
            return

        file = discord.File(prev, "hi.png")
        layout = PerfectLayout()
        await sent_msg.edit(content=None, view=layout, attachments=[file])