import re
from logging import Logger

import discord

import application_setting.my_logger as mylogger

logger: Logger = mylogger.get_logger("bot")

# メンション表記（<@123> / <@!123>）
_MENTION_PATTERN = re.compile(r"<@!?\d+>")


def build_reply(content: str) -> str:
    """メンション部分を取り除いたメッセージ本文を返信内容として返す

    Args:
        content (str): メッセージ本文

    Returns:
        str: 返信内容。本文が空の場合は空文字
    """
    return _MENTION_PATTERN.sub("", content).strip()


class EchoClient(discord.Client):
    """メンションされたら、その内容をそのまま返信するBot"""

    async def on_ready(self) -> None:
        logger.info("logged in as %s", self.user)

    async def on_message(self, message: discord.Message) -> None:
        # 自分自身(およびBot)の発言には反応しない
        if message.author.bot or self.user is None:
            return
        # 自分へのメンションが無ければ無視
        if self.user not in message.mentions:
            return

        reply = build_reply(message.content)
        if not reply:
            return
        await message.reply(reply, mention_author=False)


def create_client() -> EchoClient:
    """EchoClientを生成する"""
    intents = discord.Intents.default()
    # メッセージ本文の取得に必要(Developer Portalでの有効化も必要)
    intents.message_content = True
    return EchoClient(intents=intents)
