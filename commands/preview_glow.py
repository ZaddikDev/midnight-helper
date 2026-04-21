import json
from typing import Any

import discord
from discord import ui
from utils import api

from commands.command import Command

class PreviewGlowContainer(discord.ui.Container):
    text = discord.ui.TextDisplay("### Card preview")
    gallery = discord.ui.MediaGallery(
        discord.MediaGalleryItem("attachment://hi.png")
    )
    frame_info = discord.ui.TextDisplay("-# hi ")


class PreviewGlowLayout(discord.ui.LayoutView):
    container = PreviewGlowContainer(accent_color=discord.Color.blurple())

    def __init__(self, glowcolor: str):
        super().__init__()
        self.container.frame_info.content = f"-# Glow color: {glowcolor}"

def hex_to_rgb_string(hex_color: str) -> str:
    hex_color = hex_color.lstrip('#')
    r = int(hex_color[0:2], 16)
    g = int(hex_color[2:4], 16)
    b = int(hex_color[4:6], 16)
    return f"{r:03d}{g:03d}{b:03d}"

class PreviewGlowCommand(Command):
    def __init__(self, bot: discord.Client):
        super().__init__(bot)
        self.command = "pvglow"

    async def run(self, msg: discord.Message, args: list[str]):
        if len(args) < 2:
            await msg.reply("invalid arguments")
            return
        
        glow_code = args[1]
        if len(glow_code) != 7:
            await msg.reply("Invalid color code, must be a `#ffffff` formatted color code.")
            return

        code_fuuka = hex_to_rgb_string(glow_code)
        sent_msg = await msg.reply("<a:loading:1495130894673907842>")
        
        data = await api.fetch_prev_data(args[0])
        if data is None:
            await sent_msg.edit(content="error fetching card data")
            return
        
        data["glow_code"] = code_fuuka
        prev = await api.fetch_image(data)
        if prev is None:
            await sent_msg.edit(content="error fetching card image")
            return

        file = discord.File(prev, "hi.png")
        layout = PreviewGlowLayout(glow_code)
        await sent_msg.edit(content=None, view=layout, attachments=[file])