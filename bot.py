import discord
from discord.ext import commands
import asyncio
from datetime import datetime
import json
import os

# ===================== CONFIG =====================
TOKEN = "ton_token_wsh"
SALON_ID = 1474415137212338197
SALON_RAPPEL_ID = 1474415137212338197
SALON_LOGS_ID = 1482359491881205761
ROLE_AUTO_ID = 1482394668934234305
MON_ID = 1455987532478283786

# Rôles par niveau
ROLES_NIVEAUX = {
    1: "🥊• LVL 1",
    2: "🥊• LVL 2",
    3: "🥊• LVL 3",
    4: "🥊• LVL 4",
    5: "🥊• LVL 5",
    6: "🥊• LVL 6",
    7: "🥊• LVL 7",
    8: "🥊• LVL 8",
    9: "🥊• LVL 9",
    10: "🥊• LVL 10",
    11: "🥊• LVL 11",
    12: "🥊• LVL 12",
    13: "🥊• LVL 13",
    14: "🥊• LVL 14",
    15: "🥊• LVL 15",
    16: "🥊• LVL 16",
    17: "🥊• LVL 17",
    18: "🥊• LVL 18",
    19: "🥊• LVL 19",
    20: "🥊• LVL 20",
    21: "🥊• LVL 21",
    22: "🥊• LVL 22",
    23: "🥊• LVL 23",
    24: "🥊• LVL 24",
    25: "🥊• LVL 25",
    26: "🥊• LVL 26",
    27: "🥊• LVL 27",
    28: "🥊• LVL 28",
    29: "🥊• LVL 29",
    30: "🥊• LVL 30",
    31: "🥊• LVL 31",
    32: "🥊• LVL 32",
    33: "🥊• LVL 33",
    34: "🥊• LVL 34",
    35: "🥊• LVL 35",
    36: "🥊• LVL 36",
    37: "🥊• LVL 37",
    38: "🥊• LVL 38",
    39: "🥊• LVL 39",
    40: "🥊• LVL 40",
    41: "🥊• LVL 41",
    42: "🥊• LVL 42",
    43: "🥊• LVL 43",
    44: "🥊• LVL 44",
    45: "🥊• LVL 45",
    46: "🥊• LVL 46",
    47: "🥊• LVL 47",
    48: "🥊• LVL 48",
    49: "🥊• LVL 49",
    50: "🥊• LVL 50",
}
# ==================================================

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

# ============ SYSTÈME XP ============
def charger_xp():
    if os.path.exists("xp.json"):
        with open("xp.json", "r") as f:
            return json.load(f)
    return {}

def sauvegarder_xp(data):
    with open("xp.json", "w") as f:
        json.dump(data, f)

def get_niveau(xp):
    return int((xp / 100) ** 0.5)

xp_data = charger_xp()

@bot.event
async def on_message(message):
    if message.author.bot:
        return

    user_id = str(message.author.id)
    if user_id not in xp_data:
        xp_data[user_id] = 0

    # Bloque l'XP si le membre a le rôle nxp
    role_no_xp = discord.utils.get(message.guild.roles, name="nxp")
    if role_no_xp and role_no_xp in message.author.roles:
        await bot.process_commands(message)
        return

    # Quand quelqu'un ping ton compte
    if MON_ID in [user.id for user in message.mentions]:
        await message.channel.send(f"Le ping pas salope {message.author.mention} ?!")

    # Quand quelqu'un ping le bot
    if bot.user in message.mentions:
        await message.channel.send(f"FERME TA PUTE DE MERE SALOPE {message.author.mention}")

    ancien_niveau = get_niveau(xp_data[user_id])
    xp_data[user_id] += 10
    nouveau_niveau = get_niveau(xp_data[user_id])
    sauvegarder_xp(xp_data)

    if nouveau_niveau > ancien_niveau and nouveau_niveau <= 50:
        await message.channel.send(f"Eh toi salope {message.author.mention} ! Tu passes au **niveau {nouveau_niveau}** !")
        try:
            await message.author.send(f"Eh toi salope **{message.author.name}** ! Tu viens de passer au **niveau {nouveau_niveau}** sur le serveur ! Continue comme ça petite salope 💪")
        except:
            pass

        if ancien_niveau in ROLES_NIVEAUX:
            ancien_role = discord.utils.get(message.guild.roles, name=ROLES_NIVEAUX[ancien_niveau])
            if ancien_role and ancien_role in message.author.roles:
                await message.author.remove_roles(ancien_role)

        if nouveau_niveau in ROLES_NIVEAUX:
            nouveau_role = discord.utils.get(message.guild.roles, name=ROLES_NIVEAUX[nouveau_niveau])
            if nouveau_role:
                await message.author.add_roles(nouveau_role)

    await bot.process_commands(message)

# Commande !niveau
@bot.command()
async def niveau(ctx, member: discord.Member = None):
    member = member or ctx.author
    user_id = str(member.id)
    xp = xp_data.get(user_id, 0)
    niv = get_niveau(xp)
    embed = discord.Embed(title=f"📊 Niveau de {member.name}", color=0x00ff99)
    embed.add_field(name="Niveau", value=str(niv))
    embed.add_field(name="XP Total", value=str(xp))
    await ctx.send(embed=embed)

# Commande !top
@bot.command()
async def top(ctx):
    tries = sorted(xp_data.items(), key=lambda x: x[1], reverse=True)[:10]
    embed = discord.Embed(title="🏆 Classement XP", color=0xffd700)
    for i, (uid, xp) in enumerate(tries, 1):
        try:
            user = await bot.fetch_user(int(uid))
            niv = get_niveau(xp)
            embed.add_field(name=f"{i}. {user.name}", value=f"Niveau {niv} — {xp} XP", inline=False)
        except:
            pass
    await ctx.send(embed=embed)

# ============ SYSTÈME DE TICKETS ============
@bot.command()
async def ticket(ctx):
    guild = ctx.guild
    categorie = discord.utils.get(guild.categories, name="Tickets")
    if not categorie:
        categorie = await guild.create_category("Tickets")
    salon_ticket = await guild.create_text_channel(
        f"ticket-{ctx.author.name}",
        category=categorie
    )
    await salon_ticket.set_permissions(ctx.guild.default_role, read_messages=False)
    await salon_ticket.set_permissions(ctx.author, read_messages=True, send_messages=True)
    embed = discord.Embed(
        title="🎫 Ticket ouvert",
        description=f"Bonjour {ctx.author.mention} ! Explique ton problème salope , le staff va t'aider patiente sal.\nTape `!fermer` pour fermer le ticket.",
        color=0x00aaff
    )
    await salon_ticket.send(embed=embed)
    await ctx.send(f"✅ Ton ticket a été créé : {salon_ticket.mention}")

@bot.command()
async def fermer(ctx):
    if "ticket-" in ctx.channel.name:
        await ctx.send("🔒 Ticket fermé, suppression dans 5 secondes...")
        await asyncio.sleep(5)
        await ctx.channel.delete()

# ============ RAPPELS AUTOMATIQUES ============
async def rappels():
    await bot.wait_until_ready()
    while not bot.is_closed():
        maintenant = datetime.now()
        heure = maintenant.strftime("%H:%M")
        salon = bot.get_channel(SALON_RAPPEL_ID)
        if heure == "12:00":
            await salon.send("🍽️ C'est l'heure de manger bande pute !")
        if heure == "08:00":
            await salon.send("☀️ c'est l'heure de ce réveiller mes salope !")
        if heure == "22:30":
            await salon.send("🌙 Bonne nuit bande salope !")
        if heure == "19:00":
            await salon.send("🍽️ C'est l'heure de manger bande salope !")
        await asyncio.sleep(60)

# ============ ÉVÉNEMENTS ============
@bot.event
async def on_ready():
    print(f"✅ Bot connecté en tant que {bot.user}")
    bot.loop.create_task(rappels())

@bot.event
async def on_member_join(member):
    salon = bot.get_channel(SALON_ID)
    if salon:
        await salon.send(f"Parle salope {member.mention} !")
    role = member.guild.get_role(ROLE_AUTO_ID)
    if role:
        await member.add_roles(role)

@bot.event
async def on_member_remove(member):
    logs = bot.get_channel(SALON_LOGS_ID)
    if logs:
        await logs.send(f"📤 **{member.name}** cette salope a quitté le serveur.")

@bot.event
async def on_member_ban(guild, member):
    logs = bot.get_channel(SALON_LOGS_ID)
    if logs:
        await logs.send(f"🔨 **{member.name}** cette salope a été banni.")

@bot.event
async def on_message_delete(message):
    logs = bot.get_channel(SALON_LOGS_ID)
    if logs and not message.author.bot:
        await logs.send(f"🗑️ Message supprimé de **{message.author.name}** dans {message.channel.mention} :\n> {message.content}")

# ============ MODÉRATION ============
@bot.command()
@commands.has_permissions(kick_members=True)
async def kick(ctx, member: discord.Member, *, raison="Aucune raison"):
    await member.kick(reason=raison)
    await ctx.send(f"👢 **{member.name}** a été expulsé. Raison : {raison}")
    logs = bot.get_channel(SALON_LOGS_ID)
    if logs:
        await logs.send(f"👢 {member.name} kické par {ctx.author.name} | Raison : {raison}")

@bot.command()
@commands.has_permissions(ban_members=True)
async def ban(ctx, member: discord.Member, *, raison="Aucune raison"):
    await member.ban(reason=raison)
    await ctx.send(f"🔨 **{member.name}** a été banni. Raison : {raison}")
    logs = bot.get_channel(SALON_LOGS_ID)
    if logs:
        await logs.send(f"🔨 {member.name} banni par {ctx.author.name} | Raison : {raison}")

@bot.command()
@commands.has_permissions(ban_members=True)
async def unban(ctx, *, membre):
    bans = [entry async for entry in ctx.guild.bans()]
    for ban_entry in bans:
        user = ban_entry.user
        if str(user) == membre:
            await ctx.guild.unban(user)
            await ctx.send(f"✅ **{user.name}** ce fils de pute a été debanni.")
            return
    await ctx.send("❌ j'ai pas trouvé le fils de pute que tu voulez debans.")

@bot.command()
@commands.has_permissions(manage_roles=True)
async def mute(ctx, member: discord.Member):
    role_mute = discord.utils.get(ctx.guild.roles, name="Muted")
    if not role_mute:
        role_mute = await ctx.guild.create_role(name="Muted")
        for channel in ctx.guild.channels:
            await channel.set_permissions(role_mute, send_messages=False, speak=False)
    await member.add_roles(role_mute)
    await ctx.send(f"🔇 **{member.name}** a été mute.")

@bot.command()
@commands.has_permissions(manage_roles=True)
async def unmute(ctx, member: discord.Member):
    role_mute = discord.utils.get(ctx.guild.roles, name="Muted")
    if role_mute in member.roles:
        await member.remove_roles(role_mute)
        await ctx.send(f"🔊 **{member.name}** a été unmute.")

@bot.command()
@commands.has_permissions(manage_messages=True)
async def clear(ctx, nombre: int):
    await ctx.channel.purge(limit=nombre + 1)
    await ctx.send(f"🧹 {nombre} messages supprimés !", delete_after=3)

# ============ LOCK / UNLOCK ============
@bot.command()
@commands.has_permissions(manage_channels=True)
async def lock(ctx):
    await ctx.channel.set_permissions(ctx.guild.default_role, send_messages=False)
    await ctx.send(f"🔒 Le salon **{ctx.channel.name}** a été verrouillé !")
    logs = bot.get_channel(SALON_LOGS_ID)
    if logs:
        await logs.send(f"🔒 Salon {ctx.channel.mention} verrouillé par {ctx.author.mention}")

@bot.command()
@commands.has_permissions(manage_channels=True)
async def unlock(ctx):
    await ctx.channel.set_permissions(ctx.guild.default_role, send_messages=True)
    await ctx.send(f"🔓 Le salon **{ctx.channel.name}** a été déverrouillé !")
    logs = bot.get_channel(SALON_LOGS_ID)
    if logs:
        await logs.send(f"🔓 Salon {ctx.channel.mention} déverrouillé par {ctx.author.mention}")

# ============ ADDROLEALL / REMOVEROLEALL ============
@bot.command()
@commands.has_permissions(manage_roles=True)
async def addroleall(ctx, role: discord.Role):
    compteur = 0
    msg = await ctx.send(f"⏳ Ajout du rôle **{role.name}** en cours...")
    for member in ctx.guild.members:
        if role not in member.roles:
            try:
                await member.add_roles(role)
                compteur += 1
            except:
                pass
    await msg.edit(content=f"✅ Rôle **{role.name}** ajouté à **{compteur}** membres !")
    logs = bot.get_channel(SALON_LOGS_ID)
    if logs:
        await logs.send(f"➕ Rôle **{role.name}** ajouté à tous les membres par {ctx.author.mention}")

@bot.command()
@commands.has_permissions(manage_roles=True)
async def removeroleall(ctx, role: discord.Role):
    compteur = 0
    msg = await ctx.send(f"⏳ Suppression du rôle **{role.name}** en cours...")
    for member in ctx.guild.members:
        if role in member.roles:
            try:
                await member.remove_roles(role)
                compteur += 1
            except:
                pass
    await msg.edit(content=f"✅ Rôle **{role.name}** retiré à **{compteur}** membres !")
    logs = bot.get_channel(SALON_LOGS_ID)
    if logs:
        await logs.send(f"➖ Rôle **{role.name}** retiré à tous les membres par {ctx.author.mention}")

bot.run(TOKEN)

# Par
import os
bot.run(os.environ.get("TOKEN"))