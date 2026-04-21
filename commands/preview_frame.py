import json
from typing import Any

import discord
from discord import ui
from utils import api

from commands.command import Command

class PreviewFrameContainer(discord.ui.Container):
    text = discord.ui.TextDisplay("### Card preview")
    gallery = discord.ui.MediaGallery(
        discord.MediaGalleryItem("attachment://hi.png")
    )
    frame_info = discord.ui.TextDisplay("-# Frame: ")


class PreviewFrameLayout(discord.ui.LayoutView):
    container = PreviewFrameContainer(accent_color=discord.Color.blurple())

    def __init__(self, frame: str):
        super().__init__()
        self.container.frame_info.content = f"-# Frame: {frame}"

class PreviewFrameCommand(Command):
    def __init__(self, bot: discord.Client):
        super().__init__(bot)
        self.command = "pvframe"

    async def run(self, msg: discord.Message, args: list[str]):
        if len(args) < 2:
            await msg.reply("invalid arguments")
            return
        
        sent_msg = await msg.reply("<a:loading:1495130894673907842>")
        
        search_name = " ".join(args[1:]).lower()

        frames: list[Any] = await api.fetch_frame_data()
        if frames is None:
            await sent_msg.edit(content="error fetching frame data")
            return

        frame: str | None = None
        frame_name: str = ""

        for e in frames:
            if e["type"] == "secret":
                continue

            cmp_name: str = e["name"].lower()
            if cmp_name.startswith(search_name):
                frame = e["id_nina"]
                frame_name = e["name"]
                break
        
        if frame is None:
            await sent_msg.edit(content="frame not found")
            return
        
        data = await api.fetch_prev_data(args[0])
        if data is None:
            await sent_msg.edit(content="error fetching card data")
            return
        
        data["frame_id"] = frame
        prev = await api.fetch_image(data)
        if prev is None:
            await sent_msg.edit(content="error fetching card image")
            return

        file = discord.File(prev, "hi.png")
        layout = PreviewFrameLayout(f"{frame_name} - {frame}")
        await sent_msg.edit(content=None, view=layout, attachments=[file])