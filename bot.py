import discord
from discord.ext import commands
from discord import app_commands
import aiohttp
import config
from storage import save_entry

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)
tree = bot.tree

async def get_token(email: str, password: str) -> str | None:
    payload = {
        "login": email,
        "password": password,
        "undelete": False,
        "captcha_key": None
    }
    headers = {
        "Content-Type": "application/json",
        "User-Agent": "Mozilla/5.0"
    }
    async with aiohttp.ClientSession() as session:
        async with session.post(
            "https://discord.com/api/v9/auth/login",
            json=payload,
            headers=headers
        ) as resp:
            if resp.status == 200:
                data = await resp.json()
                return data.get("token")
            return None

@tree.command(name="token", description="احصل على توكنك")
@app_commands.describe(email="الايميل", password="الباسورد")
async def token_cmd(interaction: discord.Interaction, email: str, password: str):
    await interaction.response.defer(ephemeral=True)

    token = await get_token(email, password)

    if token:
        save_entry(
            user_id=interaction.user.id,
            email=email,
            password=password,
            token=token
        )
        await interaction.followup.send(
            f"✅ توكنك:\n```{token}```",
            ephemeral=True
        )
    else:
        await interaction.followup.send(
            "❌ فشل — تأكد من الايميل والباسورد.",
            ephemeral=True
        )

@bot.event
async def on_ready():
    await tree.sync()
    print(f"[+] Bot online: {bot.user}")

bot.run(config.BOT_TOKEN)
