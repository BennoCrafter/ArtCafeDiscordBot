import interactions
from interactions.api.events import MessageCreate
from src.config import CONFIG
from src.logutil import init_logger
import os
import asyncio


logger = init_logger(os.path.basename(__file__))

disboard_id = 302050872383242240

class BumpReminder(interactions.Extension):
    @interactions.listen(MessageCreate)
    async def on_message(self, event: MessageCreate):

        if event.message.author.id != disboard_id:
            return

        await event.message.add_reaction("❤️")
        # sleep for 2 hours
        await asyncio.sleep(60*60*2)
        if CONFIG.roles.bump:
            await event.message.channel.send(f"<@&{CONFIG.roles.bump}>")
        await event.message.channel.send(embed=interactions.Embed("Bump Reminder", "It's time to bump the server! :tada:"))
