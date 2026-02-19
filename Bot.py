# main.py
import json
import os
from typing import Dict, Any, List, Optional
from telegram import (
    Update, InlineKeyboardMarkup, InlineKeyboardButton,
    InputMediaPhoto, InputMediaVideo,
    InlineQueryResultCachedPhoto, InlineQueryResultCachedVideo
)
from telegram.ext import (
    ApplicationBuilder, CommandHandler, CallbackQueryHandler,
    InlineQueryHandler, ContextTypes
)
import random
import time
from telegram.ext import MessageHandler, filters

import json, random
from datetime import datetime
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, InputMediaPhoto, InputMediaVideo
from telegram.ext import CommandHandler, CallbackQueryHandler

import time

FLOOD_FILE = "flood.json"

def load_flood():
    try:
        return json.load(open(FLOOD_FILE))
    except:
        return {}

def save_flood(x):
    json.dump(x, open(FLOOD_FILE, "w"), indent=2)

def ensure_flood(flood, uid):
    if uid not in flood:
        flood[uid] = {
            "count": 0,
            "last_msg": 0,
            "blocked_until": 0
        }
from datetime import datetime

import re

def clean_name(n: str) -> str:
    """
    Removes rarity tags like [💍], [🐰], emojis etc.
    Example:
    'Miku [🐰]' → 'Miku'
    'Zero Two 💎' → 'Zero Two'
    """
    if not n:
        return n

    # remove [emoji] parts
    n = re.sub(r"\[.*?\]", "", n)
    # remove emojis/symbols
    n = re.sub(r"[^\w\s]", "", n)
    return n.strip()

import re
from telegram import InlineQueryResultCachedPhoto, InlineQueryResultCachedVideo

import random
import string

import re

def clean_name_for_db(name: str) -> str:
    # Removes bracketed emojis or text: [🥷], [💍], [🔥], [anything]
    return re.sub(r"\[.*?\]", "", name).strip()

# ---------------- CONFIG ----------------
TOKEN = "8273941390:AAF9eajMyQm_QKrfiS71bv4Ho4ZtX2YAdV8"
CARDS_FILE = "cards.json"
USERS_FILE = "users.json"
SHOP_IMAGE_FILE = "shop_image.json"
OWNER_ID = 6308001218
DATABASE_CHANNEL_ID = -1003412296064
START_MEDIA_FILE = "start_media.json"
MAIN_GC_ID = -1002993980502
UPDATE_CHANNEL_ID = -1003009645314

# ---------------- RARITY CHANCES ----------------
RARITY_WEIGHTS = {
    "Common": 40,
    "Rare": 25,
    "Legendary": 15,
    "Mythic": 10,
    "Radiant": 5,
    "Cosmic": 3,
    "Unbound": 1.5,
    "AMV": 0.5
}

# ---------------- Helpers ----------------
def ensure_file(path: str):
    if not os.path.exists(path):
        with open(path, "w") as f:
            json.dump({}, f)

def load(path: str) -> Dict[str, Any]:
    ensure_file(path)
    with open(path, "r") as f:
        try:
            return json.load(f)
        except Exception:
            return {}

def save(path: str, data: Dict[str, Any]):
    with open(path, "w") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
        
def is_group(update: Update):
    return update.effective_chat.type in ["group", "supergroup"]
        
# ========================= SPAWN STORAGE HELPERS =========================

SPAWN_FILE = "spawns.json"

def load_spawns():
    try:
        with open(SPAWN_FILE, "r") as f:
            return json.load(f)
    except:
        return {}

def save_spawns(data):
    with open(SPAWN_FILE, "w") as f:
        json.dump(data, f, indent=4)
        
# ========================= CHOOSE SPAWN CARD =========================

def choose_spawn_card(cards: dict):
    if not cards:
        return None

    pool = []

    # Rarity weights (same as your spawn chances)
    RARITY_WEIGHTS = {
    "Common": 40,
    "Rare": 25,
    "Legendary": 15,
    "Mythic": 10,
    "Radiant": 5,
    "Cosmic": 3,
    "Unbound": 1.5,
    "AMV": 0.5
    }

    for cid, ch in cards.items():
        rarity = ch.get("rarity_name", "Common")
        weight = RARITY_WEIGHTS.get(rarity, 1)

        try:
            pool.extend([cid] * int(weight))
        except:
            continue

    if not pool:
        return None

    return random.choice(pool)
    
def in_group(update: Update) -> bool:
    return update.effective_chat.type in ["group", "supergroup"]

def can_claim(last_time: int, cooldown: int) -> bool:
    return (time.time() - last_time) >= cooldown
    
def in_group(update: Update) -> bool:
    return update.effective_chat.type in ["group", "supergroup"]

def can_claim(last_time: int, cooldown: int) -> bool:
    return (time.time() - last_time) >= cooldown

def ensure_user(users, uid, username=None):
    """
    Universal user initializer — Works in all cases safely.
    No missing field, no errors.
    """
    if uid not in users:
        users[uid] = {
            "cards": {},
            "name": username or "User",
            "credits": 0,
            "last_daily": 0,
            "last_weekly": 0,
            "last_claim_time": 0
        }
        return users

    # Ensure all required fields exist
    users[uid].setdefault("cards", {})
    users[uid].setdefault("name", username or users[uid].get("name", "User"))
    users[uid].setdefault("credits", 0)
    users[uid].setdefault("last_daily", 0)
    users[uid].setdefault("last_weekly", 0)
    users[uid].setdefault("last_claim_time", 0)

    return users
    
# ============================================================
#                       ROLE CHECK
# ============================================================

def ensure_roles(users, uid):
    if "roles" not in users[uid]:
        users[uid]["roles"] = {
            "manage_all": False,
            "addchar": False
        }

def has_role(users, uid, role):
    ensure_roles(users, uid)
    return users[uid]["roles"].get(role, False)
    
def load_shop_image():
    ensure_file(SHOP_IMAGE_FILE)
    try:
        return json.load(open(SHOP_IMAGE_FILE))
    except:
        return {"file_id": None, "type": None}

def save_shop_image(data):
    json.dump(data, open(SHOP_IMAGE_FILE, "w"), indent=4)    

REDEEM_FILE = "redeem.json"

def load_redeem():
    try:
        return json.load(open(REDEEM_FILE))
    except:
        return {}

def save_redeem(data):
    json.dump(data, open(REDEEM_FILE, "w"), indent=2)    

def mention_html(user):
    if user.username:
        return f'<a href="tg://user?id={user.id}">@{user.username}</a>'
    return f'<a href="tg://user?id={user.id}">{user.first_name}</a>'            

                                    
def load_start_media():
    try:
        return json.load(open(START_MEDIA_FILE))
    except:
        return {"file_id": None, "type": None}

def save_start_media(data):
    json.dump(data, open(START_MEDIA_FILE, "w"), indent=2)                                                
    
async def is_user_joined(context, user_id):
    try:
        gc = await context.bot.get_chat_member(MAIN_GC_ID, user_id)
        up = await context.bot.get_chat_member(UPDATE_CHANNEL_ID, user_id)

        bad = ["left", "kicked"]

        if gc.status in bad:
            return False
        if up.status in bad:
            return False

        return True

    except:
        return False                                            
# ---------------- /claim (Daily Reset) ----------------
async def claim_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):

    # ❌ Only in group
    if not is_group(update):
        await update.message.reply_text("❌ /claim can only be used in groups!")
        return

    if not update.message:
        return

    from datetime import datetime

    uid = str(update.message.from_user.id)
    user = update.message.from_user
    username = user.first_name or user.username or "User"

    users = load(USERS_FILE)
    characters = load(CARDS_FILE)
    ensure_user(users, uid)

    # ---------------- DAILY RESET LOGIC ----------------
    today = datetime.now().strftime("%Y-%m-%d")

    # Owner immune
    if user.id != OWNER_ID:
        last_claim = users[uid].get("last_claim_date")

        if last_claim == today:
            await update.message.reply_text(
                "⏳ You have already claimed today\nCome back tomorrow!"
            )
            return

        # save today’s claim date
        users[uid]["last_claim_date"] = today
        save(USERS_FILE, users)

    # ---------------- CHARACTER SELECTION ----------------
    if not characters:
        await update.message.reply_text("❌ No characters available")
        return

    rarity_groups = {}
    for cid, ch in characters.items():
        rarity_groups.setdefault(ch.get("rarity_name", "Common"), []).append(cid)

    rarity_list = list(RARITY_WEIGHTS.keys())
    weight_list = list(RARITY_WEIGHTS.values())

    chosen_rarity = random.choices(rarity_list, weights=weight_list, k=1)[0]

    if chosen_rarity in rarity_groups and rarity_groups[chosen_rarity]:
        chosen_id = random.choice(rarity_groups[chosen_rarity])
    else:
        chosen_id = random.choice(list(characters.keys()))

    ch = characters[chosen_id]

    # save card
    users[uid]["cards"][chosen_id] = users[uid]["cards"].get(chosen_id, 0) + 1
    users[uid]["name"] = username
    save(USERS_FILE, users)

    # user tag
    tag = f"<a href='tg://user?id={uid}'>{username}</a>"

    caption = (
        f"🎉 𝘤𝘰𝘯𝘨𝘳𝘢𝘵𝘶𝘭𝘢𝘵𝘪𝘰𝘯𝘴, {tag}!\n\n"
        f"👤 𝙉𝘼𝙈𝙀 : {ch.get('name','Unknown')}\n"
        f"✨ 𝘼𝙉𝙄𝙈𝙀 : {ch.get('anime','Unknown')}\n"
        f"🎖 𝙍𝘼𝙍𝙄𝙏𝙔 : {ch.get('rarity_emoji','')} {ch.get('rarity_name','')}\n"
        f"🆔 𝙄𝘿 : {ch.get('id')}\n"
    )

    try:
        if ch.get("type") == "photo":
            await update.message.reply_photo(ch.get("file_id"), caption=caption, parse_mode="HTML")
        else:
            await update.message.reply_video(ch.get("file_id"), caption=caption, parse_mode="HTML")
    except:
        await update.message.reply_text(caption)



# ---------------- /char ----------------
async def char_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("❌ Use: /char <id>")
        return
    cid = context.args[0].strip()
    cards = load(CARDS_FILE)
    c = cards.get(cid)
    if not c:
        await update.message.reply_text("❌ Character not found")
        return
    caption = (
        f"[𝘾𝙃𝘼𝙍𝘼𝘾𝙏𝙀𝙍 𝘿𝙀𝙏𝘼𝙄𝙇]\n\n"
        f"🆔 𝙄𝘿 : {c.get('id')}\n"
        f"👤 𝙉𝘼𝙈𝙀 : {c.get('name')}\n"
        f"✨ 𝘼𝙉𝙄𝙈𝙀 : {c.get('anime')}\n"
        f"🎖 𝙍𝘼𝙍𝙄𝙏𝙔 : {c.get('rarity_emoji','')} {c.get('rarity_name','')}"
    )
    if c.get("type") == "photo":
        await update.message.reply_photo(c.get("file_id"), caption=caption)
    else:
        await update.message.reply_video(c.get("file_id"), caption=caption)


# ---------------- Favourite ----------------
async def fav_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("❌ Use: /fav <id>")
        return

    cid = context.args[0].strip()
    uid = str(update.message.from_user.id)

    users = load(USERS_FILE)
    cards = load(CARDS_FILE)
    ensure_user(users, uid)

    if cid not in users[uid]["cards"]:
        await update.message.reply_text("❌ You don't own this character")
        return

    c = cards.get(cid)
    caption = (
        f"⭐ Set Favourite?\n\n"
        f"🆔 {c.get('id')}\n"
        f"🏷 {c.get('name')}\n"
        f"✨ {c.get('anime')}\n"
        f"🎖 {c.get('rarity_emoji','')} {c.get('rarity_name','')}\n\n"
        f"Confirm?"
    )

    kb = InlineKeyboardMarkup([
        [InlineKeyboardButton("✅ Confirm", callback_data=f"fav_confirm:{uid}:{cid}")],
        [InlineKeyboardButton("❌ Cancel", callback_data=f"fav_confirm:{uid}:cancel")]
    ])

    if c.get("type") == "photo":
        await update.message.reply_photo(c.get("file_id"), caption=caption, reply_markup=kb)
    else:
        await update.message.reply_video(c.get("file_id"), caption=caption, reply_markup=kb)



# ---------------- Favourite CONFIRM CALLBACK (with owner lock) ----------------
async def fav_confirm_cb(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()

    _, owner_uid, cid = q.data.split(":")

    user_id = str(q.from_user.id)

    # ❗ Security: prevent others from pressing buttons
    if user_id != owner_uid:
        return await q.answer("⚠ This is not your favourite menu!", show_alert=True)

    users = load(USERS_FILE)
    ensure_user(users, owner_uid)

    # Cancel button
    if cid == "cancel":
        await q.edit_message_caption("❌ Cancelled")
        return

    # Ensure user owns the card
    if cid not in users[owner_uid]["cards"]:
        await q.edit_message_caption("❌ You don't own this character")
        return

    # Set favourite
    users[owner_uid]["fav"] = cid
    save(USERS_FILE, users)

    await q.edit_message_caption(f"🌟 Favourite set to {cid}!")
    
# ========================= GIFT SYSTEM (SECURE) =========================

async def gift_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    users = load(USERS_FILE)
    characters = load(CARDS_FILE)

    giver_id = str(update.message.from_user.id)
    bot_id = str(context.bot.id)

    reply_user = update.message.reply_to_message

    if not reply_user:
        await update.message.reply_text("❌ Reply to a user to gift a character")
        return

    receiver_id = str(reply_user.from_user.id)

    # Self/Bot check
    if giver_id == receiver_id:
        await update.message.reply_text("❌ You cannot gift yourself")
        return

    if receiver_id == bot_id:
        await update.message.reply_text("❌ You cannot gift to the bot")
        return

    if len(context.args) == 0:
        await update.message.reply_text("❌ Usage: /gift <character_id>")
        return

    char_id = context.args[0]

    if char_id not in characters:
        await update.message.reply_text("❌ Character does not exist")
        return

    if char_id not in users[giver_id]["cards"]:
        await update.message.reply_text("❌ You don’t own this character")
        return

    ch = characters[char_id]

    # Buttons store giver + receiver
    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton("✅ Confirm Gift", callback_data=f"giftconfirm:{giver_id}:{receiver_id}:{char_id}")],
        [InlineKeyboardButton("❌ Cancel", callback_data=f"giftcancel:{giver_id}")]
    ])

    caption = (
        f"🎁 Gift Confirmation\n\n"
        f"👤 From: {users[giver_id]['name']}\n"
        f"➡️ To: {reply_user.from_user.first_name}\n"
        f"🎖️ Character: {ch['name']} ({ch['rarity_name']})\n"
        f"🆔 ID: {char_id}"
    )

    if ch["type"] == "photo":
        await update.message.reply_photo(ch["file_id"], caption=caption, reply_markup=keyboard)
    else:
        await update.message.reply_video(ch["file_id"], caption=caption, reply_markup=keyboard)


async def gift_confirm_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    users = load(USERS_FILE)

    _, giver_id, receiver_id, char_id = q.data.split(":")

    # ❌ Only giver can confirm
    if str(q.from_user.id) != giver_id:
        await q.answer("⚠ Only the sender can confirm this gift", show_alert=True)
        return

    # Transfer item
    users[giver_id]["cards"][char_id] -= 1
    if users[giver_id]["cards"][char_id] <= 0:
        del users[giver_id]["cards"][char_id]

    users[receiver_id]["cards"][char_id] = users[receiver_id]["cards"].get(char_id, 0) + 1

    save(USERS_FILE, users)

    await q.edit_message_caption("🎁 Gift Successful!")


async def gift_cancel_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    _, giver_id = q.data.split(":")

    # ❌ Only giver can cancel
    if str(q.from_user.id) != giver_id:
        await q.answer("⚠ Only the sender can cancel this gift", show_alert=True)
        return

    await q.edit_message_caption("❌ Gift Cancelled")


# ========================= TRADE SYSTEM (SECURE) =========================

async def trade_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    users = load(USERS_FILE)
    characters = load(CARDS_FILE)

    t1 = str(update.message.from_user.id)
    bot_id = str(context.bot.id)

    reply_user = update.message.reply_to_message
    if not reply_user:
        await update.message.reply_text("❌ Reply to a user to trade")
        return

    t2 = str(reply_user.from_user.id)

    if t1 == t2:
        await update.message.reply_text("❌ You cannot trade with yourself")
        return

    if t2 == bot_id:
        await update.message.reply_text("❌ Cannot trade with bot")
        return

    if len(context.args) < 2:
        await update.message.reply_text("❌ Usage: /trade <your_id> <their_id>")
        return

    c1 = context.args[0]
    c2 = context.args[1]

    if c1 not in users[t1]["cards"]:
        await update.message.reply_text("❌ You don't own your character")
        return

    if c2 not in users[t2]["cards"]:
        await update.message.reply_text("❌ They don't own their character")
        return

    ch1 = characters[c1]
    ch2 = characters[c2]

    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton("🔄 Accept Trade", callback_data=f"tradeacc:{t1}:{t2}:{c1}:{c2}")],
        [InlineKeyboardButton("❌ Cancel", callback_data=f"tradecancel:{t1}")]
    ])

    caption = (
        f"🔄 Trade Request\n\n"
        f"👤 {users[t1]['name']} → {users[t2]['name']}\n\n"
        f"📦 Offer: {ch1['name']} ({ch1['rarity_name']})\n"
        f"📦 Requested: {ch2['name']} ({ch2['rarity_name']})"
    )

    if ch1["type"] == "photo":
        await update.message.reply_photo(ch1["file_id"], caption=caption, reply_markup=keyboard)
    else:
        await update.message.reply_video(ch1["file_id"], caption=caption, reply_markup=keyboard)


async def trade_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    users = load(USERS_FILE)

    _, t1, t2, c1, c2 = q.data.split(":")

    # ❌ Only t2 can accept
    if str(q.from_user.id) != t2:
        await q.answer("⚠ Only the target user can accept this trade", show_alert=True)
        return

    # Swap cards
    users[t1]["cards"][c1] -= 1
    if users[t1]["cards"][c1] == 0:
        del users[t1]["cards"][c1]

    users[t2]["cards"][c2] -= 1
    if users[t2]["cards"][c2] == 0:
        del users[t2]["cards"][c2]

    users[t1]["cards"][c2] = users[t1]["cards"].get(c2, 0) + 1
    users[t2]["cards"][c1] = users[t2]["cards"].get(c1, 0) + 1

    save(USERS_FILE, users)

    await q.edit_message_caption("🔄 Trade Completed Successfully!")


async def trade_cancel_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    _, t1 = q.data.split(":")

    # ❌ Only request sender can cancel
    if str(q.from_user.id) != t1:
        await q.answer("⚠ Only the trader who started this can cancel it", show_alert=True)
        return

    await q.edit_message_caption("❌ Trade Cancelled")
    
# ---------------------- FIXED FIND COMMAND ----------------------

async def find_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    cards = load(CARDS_FILE)
    users = load(USERS_FILE)

    # Check ID
    if not context.args:
        await update.message.reply_text("❌ Please use: /find <character_id>")
        return

    cid = context.args[0].strip()

    # Validate character exists
    if cid not in cards:
        await update.message.reply_text("❌ Invalid character ID\nPlease check the ID again")
        return

    ch = cards[cid]

    owners = []  # (uid, count)
    unique_users = set()

    # Collect ownership data
    for uid, data in users.items():
        cdict = data.get("cards", {})
        if cid in cdict:
            count = cdict[cid]
            owners.append((uid, count))
            unique_users.add(uid)

    # Total owners (unique persons)
    total_owners = len(unique_users)

    # If nobody owns this character
    if total_owners == 0:
        caption = (
            f"•𝙉𝘼𝙈𝙀 : {ch.get('name','Unknown')}\n"
            f"•𝘼𝙉𝙄𝙈𝙀 : {ch.get('anime','Unknown')}\n"
            f"•𝙍𝘼𝙍𝙄𝙏𝙔 : {ch.get('rarity_emoji','')} {ch.get('rarity_name','')}\n"
            f"•𝙄𝘿 : {ch.get('id')}\n\n"
            f"❗ This character is not owned by any user yet!"
        )

        try:
            if ch.get("type") == "photo":
                await update.message.reply_photo(photo=ch["file_id"], caption=caption)
            else:
                await update.message.reply_video(video=ch["file_id"], caption=caption)
        except:
            await update.message.reply_text(caption)
        return

    # Sort users by count
    owners_sorted = sorted(owners, key=lambda x: x[1], reverse=True)
    top10 = owners_sorted[:10]

    # Build caption
    caption = (
        f"•𝙉𝘼𝙈𝙀 : {ch.get('name','Unknown')}\n"
        f"•𝘼𝙉𝙄𝙈𝙀 : {ch.get('anime','Unknown')}\n"
        f"•𝙍𝘼𝙍𝙄𝙏𝙔 : {ch.get('rarity_emoji','')} {ch.get('rarity_name','')}\n"
        f"•𝙄𝘿 : {ch.get('id')}\n\n"
        f"🌍 Global Owners: {total_owners}\n"
        f"🏆 Top Owners:\n\n"
    )

    # Make list with real names
    for uid, count in top10:
        udata = users.get(uid, {})
        name = udata.get("name") or "User"
        caption += f"• <a href='tg://user?id={uid}'>{name}</a> — x{count}\n"

    # Send with media
    try:
        if ch.get("type") == "photo":
            await update.message.reply_photo(
                photo=ch["file_id"], caption=caption, parse_mode="HTML"
            )
        else:
            await update.message.reply_video(
                video=ch["file_id"], caption=caption, parse_mode="HTML"
            )
    except:
        await update.message.reply_text(caption, parse_mode="HTML")


# -------------------- /cfind --------------------
async def cfind_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = " ".join(context.args).strip().lower()
    if not query:
        return await update.message.reply_text("❗ Usage: /cfind <character name>")

    characters = load(CARDS_FILE)

    # FILTER
    results = [
        ch for ch in characters.values()
        if query in ch.get("name", "").lower()
    ]
    if not results:
        return await update.message.reply_text("❌ No characters found with that name")

    # STORE FOR PAGINATION
    context.user_data["cfind_results"] = results
    context.user_data["cfind_page"] = 0
    context.user_data["cfind_query"] = query

    return await send_cfind_page(update, context, 0)



async def send_cfind_page(update, context, page):
    results = context.user_data.get("cfind_results", [])
    total = len(results)
    per_page = 10
    pages = (total - 1) // per_page + 1

    start = page * per_page
    end = start + per_page
    chunk = results[start:end]

    text = f"📘 Search Results\n🔍 Query: `{context.user_data.get('cfind_query','')}`\n\n"

    for i, ch in enumerate(chunk, start=1):
        text += (
           f"   ---------------------------------\n\n"
           f"•|| {ch.get('rarity_emoji','')} || {ch.get('name','Unknown')}\n"
            f"•𝙄𝘿 : {ch.get('id')}\n"
            f"•𝘼𝙉𝙄𝙈𝙀 : {ch.get('anime','Unknown')}\n\n"
        )

    text += f"(Page {page+1}/{pages})"

    keyboard = []

    if page > 0:
        keyboard.append(InlineKeyboardButton("⬅ Prev", callback_data=f"cfind_prev"))
    if page < pages - 1:
        keyboard.append(InlineKeyboardButton("Next ➡", callback_data=f"cfind_next"))

    reply_markup = InlineKeyboardMarkup([keyboard])

    # First message from command
    if update.message:
        return await update.message.reply_text(text, reply_markup=reply_markup)

    # Callback edits message
    if update.callback_query:
        return await update.callback_query.edit_message_text(text, reply_markup=reply_markup)




# ---------- /cfind CALLBACK HANDLER -------
async def cfind_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query.data

    page = context.user_data.get("cfind_page", 0)

    if query == "cfind_next":
        page += 1
    elif query == "cfind_prev":
        page -= 1

    context.user_data["cfind_page"] = page

    return await send_cfind_page(update, context, page)
    
    
 # -------------------- /afind --------------------
async def afind_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    anime = " ".join(context.args).strip().lower()
    if not anime:
        return await update.message.reply_text("❗ Usage: /afind <anime name>")

    characters = load(CARDS_FILE)

    # FILTER
    results = [
        ch for ch in characters.values()
        if anime in ch.get("anime", "").lower()
    ]
    if not results:
        return await update.message.reply_text("❌ No characters found from that anime")

    # STORE FOR PAGINATION
    context.user_data["afind_results"] = results
    context.user_data["afind_page"] = 0
    context.user_data["afind_query"] = anime

    return await send_afind_page(update, context, 0)



async def send_afind_page(update, context, page):
    results = context.user_data.get("afind_results", [])
    total = len(results)
    per_page = 10
    pages = (total - 1) // per_page + 1

    start = page * per_page
    end = start + per_page
    chunk = results[start:end]

    text = f"📘 Anime Lookup\n🔍 Query: `{context.user_data.get('afind_query','')}`\n\n"

    for i, ch in enumerate(chunk, start=1):
        text += (
            f"   ---------------------------------\n\n"
           f"•|| {ch.get('rarity_emoji','')} || {ch.get('name','Unknown')}\n"
            f"•𝙄𝘿 : {ch.get('id')}\n"
            f"•𝘼𝙉𝙄𝙈𝙀 : {ch.get('anime','Unknown')}\n\n"
        )

    text += f"(Page {page+1}/{pages})"

    keyboard = []

    if page > 0:
        keyboard.append(InlineKeyboardButton("⬅ Prev", callback_data=f"afind_prev"))
    if page < pages - 1:
        keyboard.append(InlineKeyboardButton("Next ➡", callback_data=f"afind_next"))

    reply_markup = InlineKeyboardMarkup([keyboard])

    if update.message:
        return await update.message.reply_text(text, reply_markup=reply_markup)

    if update.callback_query:
        return await update.callback_query.edit_message_text(text, reply_markup=reply_markup)



# ---------- /afind CALLBACK HANDLER -------
async def afind_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query.data

    page = context.user_data.get("afind_page", 0)

    if query == "afind_next":
        page += 1
    elif query == "afind_prev":
        page -= 1

    context.user_data["afind_page"] = page

    return await send_afind_page(update, context, page)


# =============================== COLLECTION SYSTEM COMPLETE ===============================

def clean_base_name(n: str) -> str:
    """Removes rarity emojis like [🐰], [👘], [💍] from names."""
    if "[" in n:
        n = n.split("[")[0].strip()
    return n.strip()


# ---------------- COLLECTION MENU ----------------

def _build_collection_menu_text(username: str) -> str:
    return (
        f"📚 {username}'s Collection Menu\n\n"
        "Choose a view:\n"
        "• Rarity — browse by rarity\n"
        "• Name — browse by name\n"
        "• Anime — browse by anime\n"
    )

def _unique_rarities(cards):
    s = set()
    for c in cards.values():
        rn = c.get("rarity_name", "")
        if rn:
            s.add(rn)
    return sorted(list(s), key=str.lower)

def _unique_name_letters(cards):
    s = set()
    for c in cards.values():
        name = clean_base_name(c.get("name", ""))
        if name:
            s.add(name[0].upper())
    return sorted(list(s))

def _unique_name_full_list(cards):
    s = set()
    for c in cards.values():
        name = clean_base_name(c.get("name", ""))
        if name:
            s.add(name)
    return sorted(list(s), key=str.lower)

def _unique_anime_letters(cards):
    s = set()
    for c in cards.values():
        anime = c.get("anime", "")
        if anime:
            s.add(anime[0].upper())
    return sorted(list(s))

def _unique_animes_by_letter(cards, letter):
    s = set()
    for c in cards.values():
        anime = c.get("anime", "")
        if anime and anime[0].upper() == letter.upper():
            s.add(anime)
    return sorted(list(s), key=str.lower)


async def _send_collection_menu_as_reply(reply_target, owner_uid: str):
    users = load(USERS_FILE)
    owner_entry = users.get(owner_uid, {})
    owner_name = owner_entry.get("name") or f"User {owner_uid}"

    text = _build_collection_menu_text(owner_name)

    kb = [
        [InlineKeyboardButton("🔮 Rarity", callback_data=f"collection_rarity_menu:{owner_uid}")],
        [InlineKeyboardButton("🌀 Name", callback_data=f"collection_name_menu:{owner_uid}")],
        [InlineKeyboardButton("📺 Anime", callback_data=f"collection_anime_menu:{owner_uid}")],
        [InlineKeyboardButton("❌ Close Menu", callback_data=f"collection_close:{owner_uid}")]
    ]

    return await reply_target.reply_text(text=text, reply_markup=InlineKeyboardMarkup(kb))


# =============================== CALLBACK HANDLER ===============================

async def collection_cb(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()

    users = load(USERS_FILE)
    cards = load(CARDS_FILE)
    data = q.data or ""
    parts = data.split(":", 2)
    base = parts[0]

    def _owner_from_parts(p):
        if len(p) >= 2:
            return p[1]
        return str(q.from_user.id)

    # --------------- MAIN MENU ---------------
    if base == "collection_menu":
        return await _send_collection_menu_as_reply(q.message, _owner_from_parts(parts))

    # --------------- CLOSE MENU ---------------
    if base == "collection_close":
        return await q.edit_message_text("❌ Collection menu closed")

    # --------------- RARITY MENU ---------------
    if base == "collection_rarity_menu":
        owner_uid = _owner_from_parts(parts)

        owner_cards = {}
        for cid in users.get(owner_uid, {}).get("cards", {}):
            if cid in cards:
                owner_cards[cid] = cards[cid]

        rarities = _unique_rarities(owner_cards)
        if not rarities:
            return await q.edit_message_text("❌ No rarities available.")

        kb = [
            [InlineKeyboardButton(r, callback_data=f"collection_rarity_select:{owner_uid}:{r}")]
            for r in rarities
        ]
        kb.append([InlineKeyboardButton("⬅ Back", callback_data=f"collection_menu:{owner_uid}")])

        return await q.edit_message_text("🔮 Choose rarity:", reply_markup=InlineKeyboardMarkup(kb))

    if data.startswith("collection_rarity_select:"):
        _, owner_uid, rarity = data.split(":", 2)
        return await _collection_show_filtered(q, "rarity", rarity, 0, owner_uid)

    # --------------- NAME MENU ---------------
    if base == "collection_name_menu":
        owner_uid = _owner_from_parts(parts)

        owner_cards = {}
        for cid in users.get(owner_uid, {}).get("cards", {}):
            if cid in cards:
                owner_cards[cid] = cards[cid]

        letters = _unique_name_letters(owner_cards)
        if not letters:
            return await q.edit_message_text("❌ No names available")

        kb, row = [], []
        for i, L in enumerate(letters):
            row.append(InlineKeyboardButton(L, callback_data=f"collection_name_letter:{owner_uid}:{L}"))
            if (i + 1) % 8 == 0:
                kb.append(row)
                row = []
        if row:
            kb.append(row)

        kb.append([InlineKeyboardButton("⬅ Back", callback_data=f"collection_menu:{owner_uid}")])

        return await q.edit_message_text("🔤 Choose starting letter:", reply_markup=InlineKeyboardMarkup(kb))

    # --------------- NAME LETTER ---------------
    if data.startswith("collection_name_letter:"):
        _, owner_uid, letter = data.split(":", 2)

        owner_cards = {}
        for cid in users.get(owner_uid, {}).get("cards", {}):
            if cid in cards:
                owner_cards[cid] = cards[cid]

        names = _unique_name_full_list(owner_cards)

        cleaned_unique = {}
        for n in names:
            base = clean_base_name(n)
            if base.upper().startswith(letter.upper()):
                cleaned_unique[base] = True

        filtered = list(cleaned_unique.keys())

        if not filtered:
            return await q.edit_message_text("❌ No names found")

        kb = [
            [InlineKeyboardButton(n, callback_data=f"collection_name_select:{owner_uid}:{n}")]
            for n in filtered
        ]
        kb.append([InlineKeyboardButton("⬅ Back", callback_data=f"collection_name_menu:{owner_uid}")])

        return await q.edit_message_text(
            f"🔤 Names starting with '{letter}':",
            reply_markup=InlineKeyboardMarkup(kb)
        )

    # --------------- NAME SELECT ---------------
    if data.startswith("collection_name_select:"):
        _, owner_uid, name = data.split(":", 2)
        return await _collection_show_filtered(q, "name_full", name, 0, owner_uid)

    # --------------- ANIME MENU ---------------
    if base == "collection_anime_menu":
        owner_uid = _owner_from_parts(parts)

        owner_cards = {}
        for cid in users.get(owner_uid, {}).get("cards", {}):
            if cid in cards:
                owner_cards[cid] = cards[cid]

        letters = _unique_anime_letters(owner_cards)
        if not letters:
            return await q.edit_message_text("❌ No anime available")

        kb, row = [], []
        for i, L in enumerate(letters):
            row.append(InlineKeyboardButton(L, callback_data=f"collection_anime_letter:{owner_uid}:{L}"))
            if (i + 1) % 8 == 0:
                kb.append(row)
                row = []
        if row:
            kb.append(row)

        kb.append([InlineKeyboardButton("⬅ Back", callback_data=f"collection_menu:{owner_uid}")])

        return await q.edit_message_text("📺 Choose Anime Starting Letter:", reply_markup=InlineKeyboardMarkup(kb))

    # --------------- ANIME LETTER ---------------
    if data.startswith("collection_anime_letter:"):
        _, owner_uid, letter = data.split(":", 2)

        owner_cards = {}
        for cid in users.get(owner_uid, {}).get("cards", {}):
            if cid in cards:
                owner_cards[cid] = cards[cid]

        animes = _unique_animes_by_letter(owner_cards, letter)
        if not animes:
            return await q.edit_message_text("❌ No anime found")

        kb = [
            [InlineKeyboardButton(a, callback_data=f"collection_anime_select:{owner_uid}:{a}")]
            for a in animes
        ]
        kb.append([InlineKeyboardButton("⬅ Back", callback_data=f"collection_anime_menu:{owner_uid}")])

        return await q.edit_message_text(
            f"📺 Anime starting with '{letter}':",
            reply_markup=InlineKeyboardMarkup(kb)
        )

    # --------------- ANIME SELECT ---------------
    if data.startswith("collection_anime_select:"):
        _, owner_uid, anime = data.split(":", 2)
        return await _collection_show_filtered(q, "anime", anime, 0, owner_uid)

    # --------------- CARD NAVIGATE ---------------
    if data.startswith("collection_nav:"):
        _, owner_uid, ftype, fval, pos = data.split(":", 4)
        return await _collection_show_filtered(q, ftype, fval, int(pos), owner_uid)

    return await q.answer("Unknown action.")


# =============================== CARD DISPLAY ===============================

async def _collection_show_filtered(q, filter_type, filter_value, pos=0, owner_uid=None):
    users = load(USERS_FILE)
    cards = load(CARDS_FILE)

    if owner_uid is None:
        owner_uid = str(q.from_user.id)

    user_cards = users.get(owner_uid, {}).get("cards", {})
    if not user_cards:
        return await q.edit_message_text("❌ No characters for this user")

    cids = []
    for cid in user_cards:
        c = cards.get(cid)
        if not c:
            continue

        name_clean = clean_base_name(c.get("name", ""))

        if filter_type == "rarity" and c.get("rarity_name") == filter_value:
            cids.append(cid)

        elif filter_type == "name_full" and name_clean == filter_value:
            cids.append(cid)

        elif filter_type == "anime" and c.get("anime") == filter_value:
            cids.append(cid)

    if not cids:
        return await q.edit_message_text("❌ No characters found")

    total = len(cids)
    pos = max(0, min(pos, total - 1))
    cid = cids[pos]
    ch = cards[cid]

    caption = (
        f"Name: {clean_base_name(ch.get('name'))}\n"
        f"Anime: {ch.get('anime')}\n"
        f"Rarity: {ch.get('rarity_emoji')} {ch.get('rarity_name')}\n"
        f"ID: {cid}\n"
        f"[{pos+1}/{total}]"
    )

    nav = []
    if pos > 0:
        nav.append(InlineKeyboardButton("⬅ Prev",
            callback_data=f"collection_nav:{owner_uid}:{filter_type}:{filter_value}:{pos-1}"))
    if pos < total - 1:
        nav.append(InlineKeyboardButton("Next ➡",
            callback_data=f"collection_nav:{owner_uid}:{filter_type}:{filter_value}:{pos+1}"))

    kb = []
    if nav:
        kb.append(nav)
    kb.append([InlineKeyboardButton("⬅ Back to Menu", callback_data=f"collection_menu:{owner_uid}")])

    markup = InlineKeyboardMarkup(kb)

    try:
        if ch.get("type") == "photo":
            return await q.edit_message_media(
                InputMediaPhoto(media=ch["file_id"], caption=caption),
                reply_markup=markup
            )
        else:
            return await q.edit_message_media(
                InputMediaVideo(media=ch["file_id"], caption=caption),
                reply_markup=markup
            )
    except:
        return await q.edit_message_caption(caption, reply_markup=markup)

# ======================= HAREM FILTER SYSTEM ============================

def normalize(x):
    return (x or "").strip().lower()


def ensure_filter(users, uid):
    if "filter" not in users[uid]:
        users[uid]["filter"] = {"type": "none", "value": None}


def apply_harem_filter(uid, cards, user_cards, users):
    f = users[uid].get("filter", {"type": "none", "value": None})
    ftype = f["type"]
    fval = normalize(f["value"])

    if ftype == "none":
        return user_cards

    filtered = {}

    for cid, cnt in user_cards.items():
        c = cards.get(cid)
        if not c:
            continue

        name = normalize(c.get("name"))
        anime = normalize(c.get("anime"))
        rarity = normalize(c.get("rarity_name"))

        # rarity filter
        if ftype == "rarity":
            if fval == rarity:
                filtered[cid] = cnt

        # character filter (partial match)
        elif ftype == "char":
            if fval in name:
                filtered[cid] = cnt

        # anime filter (partial match)
        elif ftype == "anime":
            if fval in anime:
                filtered[cid] = cnt

    return filtered


# ======================= HAREM PAGE BUILDER ============================

def build_harem_page(uid: str, page: int, username: str):
    users = load(USERS_FILE)
    cards = load(CARDS_FILE)

    ensure_user(users, uid)
    ensure_filter(users, uid)

    owned = users[uid]["cards"]
    filtered = apply_harem_filter(uid, cards, owned, users)

    if not filtered:
        return ("❌ No characters found (filtered) Use /hmode reset or remove filter",
                None, None)

    fav = users[uid].get("fav")

    # group by anime
    anime_map = {}
    for cid, cnt in filtered.items():
        c = cards.get(cid)
        if not c:
            continue
        anime_map.setdefault(c.get("anime", "Unknown"), []).append((cid, c, cnt))

    anime_keys = sorted(anime_map.keys(), key=str.lower)

    flat = []
    for anime in anime_keys:
        chars = sorted(anime_map[anime], key=lambda x: x[1].get("name","").lower())
        for cid, c, cnt in chars:
            flat.append((anime, cid, c, cnt))

    per_page = 10
    total = len(flat)
    total_pages = max(1, (total - 1)//per_page + 1)
    page = max(1, min(page, total_pages))

    slice_chars = flat[(page-1)*per_page : page*per_page]

    grouped = {}
    order = []
    for anime, cid, c, cnt in slice_chars:
        if anime not in grouped:
            grouped[anime] = []
            order.append(anime)
        grouped[anime].append((cid, c, cnt))

    # TEXT BUILD
    text = f"𓆩♡𓆪 {username}'s Harem\n\n⟢ Curated Companions Archive\n\n"

    fav_card = cards.get(fav)
    if fav_card:
        text += f"🌟 Favourite: {fav_card.get('name')} {fav_card.get('rarity_emoji','')}\n\n"

    for anime in order:
        text += f"⟢ {anime}\n"
        for cid, c, cnt in grouped[anime]:
            text += f"   ➥ {cid} ‖ {c.get('rarity_emoji','')} ‖ {c.get('name')} ×{cnt}\n"
        text += "\n"

    text += f"Page {page}/{total_pages}\n"

    kb_rows = []
    nav = []
    if page > 1:
        nav.append(InlineKeyboardButton("⬅ Prev", callback_data=f"harem:{page-1}"))
    if page < total_pages:
        nav.append(InlineKeyboardButton("Next ➡", callback_data=f"harem:{page+1}"))
    if nav:
        kb_rows.append(nav)

    kb_rows.append([
        InlineKeyboardButton("collection 🌐",
                             switch_inline_query_current_chat=f"collection.{uid}"),
        InlineKeyboardButton("Open Collection", callback_data=f"collection_menu:{uid}")
    ])

    return text, InlineKeyboardMarkup(kb_rows), fav_card

async def harem_page_cb(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()

    _, pg = q.data.split(":")
    page = int(pg)

    uid = str(q.from_user.id)
    username = q.from_user.first_name or q.from_user.username or "User"

    text, kb, fav_card = build_harem_page(uid, page, username)

    if fav_card:
        try:
            if fav_card["type"] == "photo":
                media = InputMediaPhoto(fav_card["file_id"], caption=text)
            else:
                media = InputMediaVideo(fav_card["file_id"], caption=text)
            await q.edit_message_media(media=media, reply_markup=kb)
        except:
            try:
                await q.edit_message_caption(text, reply_markup=kb)
            except:
                await q.edit_message_text(text, reply_markup=kb)
    else:
        await q.edit_message_text(text, reply_markup=kb)

# ======================= HAREM COMMAND ============================

async def harem_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = str(update.message.from_user.id)
    username = update.message.from_user.first_name or update.message.from_user.username or "User"

    # 🔒 CHECK JOIN REQUIREMENT
    joined = await is_user_joined(context, int(uid))
    if not joined:
        kb = [
            [InlineKeyboardButton("Join Main GC", url="https://t.me/crush_main_group")],
            [InlineKeyboardButton("Join Update Channel", url="https://t.me/crush_update")],
            [InlineKeyboardButton("I Joined ✓", callback_data="check_harem_join")]
        ]
        return await update.message.reply_text(
            "🔒 To access your harem, please join both channels:",
            reply_markup=InlineKeyboardMarkup(kb)
        )

    # 🔓 User joined — show harem normally
    text, kb, fav_card = build_harem_page(uid, 1, username)

    if fav_card:
        if fav_card.get("type") == "photo":
            await update.message.reply_photo(fav_card["file_id"], caption=text, reply_markup=kb)
        else:
            await update.message.reply_video(fav_card["file_id"], caption=text, reply_markup=kb)
    else:
        await update.message.reply_text(text, reply_markup=kb)

async def harem_join_check(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    uid = str(q.from_user.id)

    joined = await is_user_joined(context, int(uid))

    if not joined:
        return await q.answer("❌ You still haven't joined both channels!", show_alert=True)

    await q.answer("✅ Welcome! Opening your Harem...", show_alert=True)

    username = q.from_user.first_name or q.from_user.username or "User"
    text, kb, fav_card = build_harem_page(uid, 1, username)

    if fav_card:
        try:
            if fav_card["type"] == "photo":
                await q.edit_message_media(
                    InputMediaPhoto(fav_card["file_id"], caption=text),
                    reply_markup=kb
                )
            else:
                await q.edit_message_media(
                    InputMediaVideo(fav_card["file_id"], caption=text),
                    reply_markup=kb
                )
        except:
            await q.edit_message_caption(text, reply_markup=kb)
    else:
        await q.edit_message_text(text, reply_markup=kb)

# ======================= HM0DE (RARITY FILTER) ============================

async def hmode_cmd(update, context):
    users = load(USERS_FILE)
    uid = str(update.effective_user.id)
    ensure_user(users, uid)
    ensure_filter(users, uid)

    kb = []
    rarities = sorted({c.get("rarity_name") for c in load(CARDS_FILE).values() if c.get("rarity_name")})

    row = []
    for r in rarities:
        row.append(InlineKeyboardButton(r, callback_data=f"hmode_r:{r}"))
        if len(row) == 2:
            kb.append(row)
            row = []
    if row:
        kb.append(row)

    kb.append([InlineKeyboardButton("Reset", callback_data="hmode_reset")])

    await update.message.reply_text("Select rarity filter:", reply_markup=InlineKeyboardMarkup(kb))


async def hmode_callback(update, context):
    q = update.callback_query
    await q.answer()
    uid = str(q.from_user.id)

    users = load(USERS_FILE)
    ensure_user(users, uid)
    ensure_filter(users, uid)

    if q.data == "hmode_reset":
        users[uid]["filter"] = {"type": "none", "value": None}
        save(USERS_FILE, users)
        await q.edit_message_text("🔄 Filter reset")
        return

    _, rarity = q.data.split(":", 1)

    users[uid]["filter"] = {"type": "rarity", "value": rarity}
    save(USERS_FILE, users)
    await q.edit_message_text(f"✨ Rarity filter applied: {rarity}")


# ======================= CM0DE (CHAR NAME PARTIAL) ============================

async def cmode_cmd(update, context):
    if not context.args:
        await update.message.reply_text("❌ Usage: /cmode <character name>")
        return

    uid = str(update.effective_user.id)
    query = normalize(" ".join(context.args))

    users = load(USERS_FILE)
    ensure_user(users, uid)
    ensure_filter(users, uid)

    cards = load(CARDS_FILE)
    owned = users[uid]["cards"]

    found = False
    for cid in owned:
        c = cards.get(cid)
        if c and query in normalize(c.get("name")):
            found = True
            break

    if not found:
        await update.message.reply_text("❌ No matching character found")
        return

    users[uid]["filter"] = {"type": "char", "value": query}
    save(USERS_FILE, users)
    await update.message.reply_text(f"✨ Character filter applied: {query}")


# ======================= AM0DE (ANIME NAME PARTIAL) ============================

async def amode_cmd(update, context):
    if not context.args:
        await update.message.reply_text("❌ Usage: /amode <anime>")
        return

    uid = str(update.effective_user.id)
    query = normalize(" ".join(context.args))

    users = load(USERS_FILE)
    ensure_user(users, uid)
    ensure_filter(users, uid)

    cards = load(CARDS_FILE)
    owned = users[uid]["cards"]

    found = False
    for cid in owned:
        c = cards.get(cid)
        if c and query in normalize(c.get("anime")):
            found = True
            break

    if not found:
        await update.message.reply_text("❌ No matching anime found")
        return

    users[uid]["filter"] = {"type": "anime", "value": query}
    save(USERS_FILE, users)
    await update.message.reply_text(f"✨ Anime filter applied: {query}")
        





# ---------------- INLINE QUERY HANDLER (PRO VERSION) ----------------

async def inline_query_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    iq = update.inline_query
    query = (iq.query or "").strip()

    print("INLINE QUERY RECEIVED:", query)

    users = load(USERS_FILE)
    cards = load(CARDS_FILE)

    uid = str(iq.from_user.id)

    # If user has no cards
    if uid not in users or not users[uid].get("cards"):
        return await iq.answer([], is_personal=True, cache_time=1)

    # USER'S CARDS (base list)
    user_card_ids = list(users[uid]["cards"].keys())

    # ------------------------------
    # 1️⃣ Inline search: BY NAME
    # ------------------------------
    if query and not ":" in query and not query.isdigit():
        filtered = []
        for cid in user_card_ids:
            c = cards.get(cid)
            if not c:
                continue
            if query.lower() in c.get("name", "").lower():
                filtered.append(cid)

        return await _inline_send_cards(iq, filtered, cards, users, uid)

    # ------------------------------
    # 2️⃣ Inline search: BY USER ID
    # ------------------------------
    if query.isdigit():
        other_uid = query
        if other_uid not in users or not users[other_uid].get("cards"):
            return await iq.answer([], is_personal=True, cache_time=1)
        
        other_ids = list(users[other_uid]["cards"].keys())
        return await _inline_send_cards(iq, other_ids, cards, users, other_uid)

    # ------------------------------
    # 3️⃣ Inline search: rarity:Name
    # Example:   rarity:Mythic
    # ------------------------------
    if query.lower().startswith("rarity:"):
        rar = query.split(":",1)[1].strip().lower()

        rar_list = []
        for cid in user_card_ids:
            c = cards.get(cid)
            if c and c.get("rarity_name","").lower() == rar:
                rar_list.append(cid)

        return await _inline_send_cards(iq, rar_list, cards, users, uid)

    # ------------------------------
    # 4️⃣ Inline search: anime:Name
    # Example: anime:One Piece
    # ------------------------------
    if query.lower().startswith("anime:"):
        an = query.split(":",1)[1].strip().lower()

        anime_list = []
        for cid in user_card_ids:
            c = cards.get(cid)
            if c and an in c.get("anime","").lower():
                anime_list.append(cid)

        return await _inline_send_cards(iq, anime_list, cards, users, uid)

    # ------------------------------
    # 5️⃣ Default: show full collection
    # ------------------------------
    return await _inline_send_cards(iq, user_card_ids, cards, users, uid)



# ---------------- INLINE RESULT SENDER ----------------

async def _inline_send_cards(iq, cid_list, cards, users, owner_uid):
    """ Creates InlineQueryResult list and sends it """
    results = []
    idx = 0

    for cid in cid_list:
        c = cards.get(cid)
        if not c:
            continue

        title = f"{c.get('name')} • {c.get('anime')}"
        desc = f"ID:{cid} {c.get('rarity_emoji','')} ×{users[owner_uid]['cards'][cid]}"

        if c.get("type") == "photo":
            results.append(
                InlineQueryResultCachedPhoto(
                    id=str(idx),
                    photo_file_id=c["file_id"],
                    title=title,
                    description=desc,
                )
            )
        else:
            results.append(
                InlineQueryResultCachedVideo(
                    id=str(idx),
                    video_file_id=c["file_id"],
                    mime_type="video/mp4",
                    title=title,
                    description=desc,
                )
            )

        idx += 1
        if idx >= 50:   # LIMIT (Telegram max recommended 50)
            break

    return await iq.answer(results, is_personal=True, cache_time=1)
    
# ===================== MESSAGE COUNTER WITH ANTI-FLOOD + OWNER IMMUNITY =====================

async def message_counter(update: Update, context: ContextTypes.DEFAULT_TYPE):

    if not is_group(update):
        return
    if not update.message:
        return
    if update.message.from_user and update.message.from_user.is_bot:
        return

    uid = str(update.message.from_user.id)
    now = time.time()

    # ---------------- OWNER IMMUNITY FROM FLOOD BLOCK ----------------
    if update.message.from_user.id != OWNER_ID:

        flood = load_flood()
        ensure_flood(flood, uid)
        f = flood[uid]

        # If already blocked → skip spawn-count but allow message in chat
        if f["blocked_until"] > now:
            save_flood(flood)
            return

        # Anti-flood detection
        if now - f["last_msg"] <= 1:
            f["count"] += 1
        else:
            f["count"] = 1

        f["last_msg"] = now

        # Block if 10 spam messages in 1 second
        if f["count"] >= 10:
            f["blocked_until"] = now + 600  # 10 minutes
            f["count"] = 0
            save_flood(flood)

            await update.message.reply_text(
                "⛔ Don't spam!\n You are blocked for 10 minutes"
            )
            return

        save_flood(flood)

    # ============ NORMAL SPAWN SYSTEM ============
    chat_id = str(update.effective_chat.id)
    spawns = load_spawns()

    if chat_id not in spawns:
        spawns[chat_id] = {
            "msg_count": 0,
            "spawn_interval": 100,
            "active_spawn": None
        }

    entry = spawns[chat_id]

    # Increase message count (even if previous spawn is active)
    entry["msg_count"] += 1

    # Spawn a new character every interval no matter what
    if entry["msg_count"] >= entry["spawn_interval"]:
        entry["msg_count"] = 0

        cards = load(CARDS_FILE)
        chosen = choose_spawn_card(cards)

        if chosen:
            ch = cards[chosen]
            name = ch.get("name", "")
            allowed = [name.lower()] + [w.lower() for w in name.split()]

            entry["active_spawn"] = {
                "char_id": chosen,
                "allowed": allowed
            }

            save_spawns(spawns)

            caption = (
                f"{ch.get('rarity_emoji','')} A new character has spawned!\n"
                f"Use /crush <name> to claim it!"
            )

            try:
                if ch.get("type") == "photo":
                    await update.message.reply_photo(ch["file_id"], caption=caption)
                else:
                    await update.message.reply_video(ch["file_id"], caption=caption)
            except:
                await update.message.reply_text(caption)

    save_spawns(spawns)


# ===================== OWNER /nowspawn (force spawn a specific id) =====================

async def nowspawn_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # only groups
    if not is_group(update):
        await update.message.reply_text("❌ /nowspawn can only be used in groups")
        return

    # owner only
    if update.effective_user.id != OWNER_ID:
        await update.message.reply_text("❌ Only owner can use /nowspawn")
        return

    if not context.args:
        await update.message.reply_text("❌ Usage: /nowspawn <character_id>")
        return

    cid = context.args[0].strip()
    cards = load(CARDS_FILE)
    if cid not in cards:
        await update.message.reply_text("❌ Invalid character ID")
        return

    ch = cards[cid]
    rarity_emoji = ch.get("rarity_emoji", "")
    name = ch.get("name", "")

    chat_id = str(update.effective_chat.id)
    spawns = load_spawns()

    if chat_id not in spawns:
        spawns[chat_id] = {
            "msg_count": 0,
            "spawn_interval": 100,
            "active_spawn": None
        }

    allowed = list({name.lower()} | {w.lower() for w in name.split()})

    # Set (or replace) active spawn immediately
    spawns[chat_id]["active_spawn"] = {
        "char_id": cid,
        "allowed": allowed
    }
    spawns[chat_id]["msg_count"] = 0
    save_spawns(spawns)

    caption = f"{rarity_emoji} Owner spawned a character!\nUse /crush <name> to claim it!"
    try:
        if ch.get("type") == "photo":
            await update.message.reply_photo(ch["file_id"], caption=caption)
        else:
            await update.message.reply_video(ch["file_id"], caption=caption)
    except:
        await update.message.reply_text(caption)


# ========================= CRUSH COMMAND (WORKING) =========================

async def crush_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):

    if not update.message:
        return

    uid = str(update.message.from_user.id)

    # ========== FLOOD BLOCK CHECK (owner immune) ==========
    if update.message.from_user.id != OWNER_ID:
        flood = load_flood()
        ensure_flood(flood, uid)

        if flood[uid]["blocked_until"] > time.time():
            await update.message.reply_text(
                "⛔ You are blocked for 10 minutes\nYou cannot use /crush"
            )
            return

    # ========== MUST BE GROUP ==========
    if not is_group(update):
        await update.message.reply_text("❌ /crush only works in groups!")
        return

    chat_id = str(update.effective_chat.id)
    args = context.args

    spawns = load_spawns()
    users = load(USERS_FILE)

    # Check for active spawn
    if chat_id not in spawns or not spawns[chat_id].get("active_spawn"):
        await update.message.reply_text("❌ No character is currently spawned!")
        return

    active = spawns[chat_id]["active_spawn"]

    if not args:
        await update.message.reply_text("Usage: /crush <name>")
        return

    guess = " ".join(args).lower().strip()

    if guess not in active["allowed"]:
        await update.message.reply_text("❌ Incorrect name!")
        return

    # Correct
    char_id = active["char_id"]

    if uid not in users:
        users[uid] = {"cards": {}, "name": update.message.from_user.first_name, "fav": None}

    users[uid]["cards"][char_id] = users[uid]["cards"].get(char_id, 0) + 1
    save(USERS_FILE, users)

    cards = load(CARDS_FILE)
    ch = cards[char_id]

    # Remove spawn
    spawns[chat_id]["active_spawn"] = None
    spawns[chat_id]["msg_count"] = 0
    save_spawns(spawns)

    caption = (
        f"💘 Character Crushed by {update.message.from_user.first_name}\n\n"
        f"🌟 𝙉𝘼𝙈𝙀 : {ch['name']}\n"
        f"🎞 𝘼𝙉𝙄𝙈𝙀 : {ch['anime']}\n"
        f"🎖 𝙍𝘼𝙍𝙄𝙏𝙔 : {ch.get('rarity_emoji','')} {ch.get('rarity_name','')}\n"
        f"🆔 𝙄𝘿 : {ch.get('id')}\n"
    )

    try:
        if ch["type"] == "photo":
            await update.message.reply_photo(ch["file_id"], caption=caption)
        else:
            await update.message.reply_video(ch["file_id"], caption=caption)
    except:
        await update.message.reply_text(caption)
    
#---------------BALANCE------------------- 
async def balance_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    users = load(USERS_FILE)

    # If user replied to someone → show their balance
    if update.message.reply_to_message:
        target = update.message.reply_to_message.from_user
    else:
        target = update.effective_user

    tid = str(target.id)

    # auto-create if missing
    if tid not in users:
        users[tid] = {"cards": {}, "name": target.first_name, "credits": 0}
        save(USERS_FILE, users)

    bal = users[tid].get("credits", 0)

    await update.message.reply_text(
        f"💳 Balance for {target.first_name}:\n"
        f"💸 {bal} credits"
    )
    
# =============== DAILY (NEXT-DAY AUTO RESET) =================

from datetime import datetime  # <-- यह ऊपर imports में ज़रूर होना चाहिए

async def daily_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user

    # Only in groups
    if not in_group(update):
        await update.message.reply_text("❌ This command can only be used in groups")
        return

    users = load(USERS_FILE)
    uid = str(user.id)

    users = ensure_user(users, uid, user.first_name)

    # OWNER unlimited claims
    if user.id == OWNER_ID:
        reward = random.randint(10, 15)
        users[uid]["credits"] += reward
        save(USERS_FILE, users)
        await update.message.reply_text(
            f"👑 Owner Bonus!\nYou received 💸 {reward} credits"
        )
        return

    # TODAY’s date string (e.g., "2025-11-28")
    today = datetime.utcnow().strftime("%Y-%m-%d")

    # If user already claimed today
    if users[uid].get("last_daily") == today:
        await update.message.reply_text(
            "⏳ You already collected your daily reward today\nCome back tomorrow!"
        )
        return

    # First time claiming today → Give reward
    reward = random.randint(10, 15)
    users[uid]["credits"] += reward
    users[uid]["last_daily"] = today  # store date, not timestamp

    save(USERS_FILE, users)

    await update.message.reply_text(
        f"🎁 Daily Reward Collected!\nYou received 💸 {reward} credits"
    )
    
#-----------------WEEKLY-------------------
async def weekly_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user

    if not in_group(update):
        await update.message.reply_text("❌ This command can only be used in groups")
        return

    users = load(USERS_FILE)
    uid = str(user.id)

    # AUTO-FIX for user data
    users = ensure_user(users, uid, user.first_name)

    # OWNER no cooldown
    if user.id == OWNER_ID:
        reward = random.randint(30, 40)
        users[uid]["credits"] += reward
        save(USERS_FILE, users)
        await update.message.reply_text(f"👑 Owner Bonus!\nYou received 💸 {reward} credits")
        return

    last = users[uid]["last_weekly"]

    if not can_claim(last, 604800):
        remaining = int(604800 - (time.time() - last))
        days = remaining // 86400
        hours = (remaining % 86400) // 3600
        await update.message.reply_text(
            f"⏳ Weekly already claimed.\nRetry in {days}d {hours}h"
        )
        return

    reward = random.randint(30, 40)
    users[uid]["credits"] += reward
    users[uid]["last_weekly"] = time.time()

    save(USERS_FILE, users)

    await update.message.reply_text(
        f"🎉 Weekly Reward Collected!\nYou received 💸 {reward} credits"
    )

# ---------------- /pay ----------------
async def pay_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    uid = str(user.id)

    # Must be used in reply
    if not update.message.reply_to_message:
        await update.message.reply_text("❌ Reply to a user and use: /pay <amount>")
        return

    # Must include amount
    if not context.args:
        await update.message.reply_text("❌ Usage: /pay <amount>")
        return

    try:
        amount = int(context.args[0])
        if amount <= 0:
            await update.message.reply_text("❌ Amount must be positive")
            return
    except:
        await update.message.reply_text("❌ Invalid amount!")
        return

    # Sender & Receiver
    receiver = update.message.reply_to_message.from_user
    rid = str(receiver.id)

    # ❌ Prevent paying to self
    if rid == uid:
        await update.message.reply_text("❌ You can't pay yourself!")
        return

    # ❌ Prevent paying the bot
    if receiver.id == context.bot.id:
        await update.message.reply_text("❌ You cannot pay credits to the bot!")
        return

    users = load(USERS_FILE)
    ensure_user(users, uid, user.first_name)
    ensure_user(users, rid, receiver.first_name)

    # Check balance
    if users[uid]["credits"] < amount:
        await update.message.reply_text(
            f"❌ Not enough credits!\nYou have only 💸 {users[uid]['credits']}."
        )
        return

    # Transfer credits
    users[uid]["credits"] -= amount
    users[rid]["credits"] += amount

    save(USERS_FILE, users)

    # Tag both users
    sender_tag = f"<a href='tg://user?id={uid}'>{user.first_name}</a>"
    receiver_tag = f"<a href='tg://user?id={rid}'>{receiver.first_name}</a>"

    await update.message.reply_text(
        f"💸 <b>Credit Transfer Successful!</b>\n\n"
        f"{sender_tag} ➜ {receiver_tag}\n"
        f"Transferred: <b>{amount} credits</b>",
        parse_mode="HTML"
    )


# ---------------------- DAILY SHOP SYSTEM COMPLETE (FULLY SECURE) ----------------------

# Rarity configs
RARITY_PRICES = {
    "Common": 10,
    "Rare": 25,
    "Legendary": 50,
    "Mythic": 100,
    "Radiant": 200,
    "Cosmic": 350,
    "Unbound": 500,
    "AMV": 800
}

RARITY_EMOJI = {
    "Common": "⚪",
    "Rare": "🟣",
    "Legendary": "🟡",
    "Mythic": "💎",
    "Radiant": "🔮",
    "Cosmic": "🧬",
    "Unbound": "🚬",
    "AMV": "🎬"
}

DAILY_SHOP_FILE = "daily_shop.json"
SHOP_IMAGE_FILE = "shop_image.json"


def load_shop():
    try:
        return json.load(open(DAILY_SHOP_FILE))
    except:
        return {}

def save_shop(x):
    json.dump(x, open(DAILY_SHOP_FILE, "w"), indent=2)


def load_shop_image():
    try:
        return json.load(open(SHOP_IMAGE_FILE))
    except:
        return {"file_id": None, "type": None}


def save_shop_image(d):
    json.dump(d, open(SHOP_IMAGE_FILE, "w"), indent=2)


def generate_daily_shop(cards):
    shop = {}
    for rarity in RARITY_PRICES:
        pool = [
            c["id"] for c in cards.values()
            if c.get("rarity_name", "").lower() == rarity.lower()
        ]
        shop[rarity] = random.choice(pool) if pool else None
    return shop


# ----------------------- /shop COMMAND -----------------------

async def shop_cmd(update, context):
    uid = str(update.effective_user.id)
    user = update.effective_user

    users = load(USERS_FILE)
    ensure_user(users, uid)
    save(USERS_FILE, users)

    cards = load(CARDS_FILE)
    shop_db = load_shop()
    today = datetime.now().strftime("%Y-%m-%d")

    # refresh daily
    if uid not in shop_db or shop_db[uid]["date"] != today:
        shop_db[uid] = {
            "date": today,
            "shop": generate_daily_shop(cards)
        }
        save_shop(shop_db)

    username = user.first_name or "User"
    balance = users[uid]["credits"]

    caption = (
        f"🛍️ {username}'s Daily Shop\n"
        f"💳 Balance: {balance} 💸\n"
        f"📅 Valid Today Only\n\n"
        "Choose a rarity:"
    )

    keyboard = []
    row = []
    for rar, price in RARITY_PRICES.items():
        txt = f"{RARITY_EMOJI[rar]} : {price} 💸"
        row.append(InlineKeyboardButton(txt, callback_data=f"shop_rarity:{uid}:{rar}"))
        if len(row) == 2:
            keyboard.append(row)
            row = []
    if row:
        keyboard.append(row)

    img = load_shop_image()

    if img["file_id"]:
        if img["type"] == "photo":
            await update.message.reply_photo(
                img["file_id"], caption=caption,
                reply_markup=InlineKeyboardMarkup(keyboard)
            )
        else:
            await update.message.reply_video(
                img["file_id"], caption=caption,
                reply_markup=InlineKeyboardMarkup(keyboard)
            )
        return

    await update.message.reply_text(
        caption,
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


# ============================================================
# ✅ SECURE RARITY SELECT
# ============================================================

async def shop_rarity_callback(update, context):
    q = update.callback_query
    await q.answer()

    _, owner_uid, rarity = q.data.split(":")
    user_id = str(q.from_user.id)

    # security
    if user_id != owner_uid:
        return await q.answer("⚠ This is not your shop!", show_alert=True)

    shop_db = load_shop()
    if owner_uid not in shop_db:
        return await q.answer("⚠ Shop not found!", show_alert=True)

    cards = load(CARDS_FILE)
    cid = shop_db[owner_uid]["shop"].get(rarity)

    if not cid or cid not in cards:
        return await q.edit_message_caption("❌ No character available")

    ch = cards[cid]
    price = RARITY_PRICES[rarity]
    emoji = RARITY_EMOJI[rarity]

    caption = (
        f"{emoji} {price} 💸\n"
        f"• Name: {ch['name']}\n"
        f"• Anime: {ch['anime']}\n"
        f"• ID: {cid}\n\n"
        "Do you want to buy this character?"
    )

    kb = InlineKeyboardMarkup([
        [InlineKeyboardButton("✅ Buy", callback_data=f"shop_buy:{owner_uid}:{cid}:{price}")],
        [InlineKeyboardButton("⬅ Back", callback_data=f"shop_back:{owner_uid}")]
    ])

    try:
        if ch["type"] == "photo":
            await q.edit_message_media(InputMediaPhoto(ch["file_id"], caption=caption), reply_markup=kb)
        else:
            await q.edit_message_media(InputMediaVideo(ch["file_id"], caption=caption), reply_markup=kb)
    except:
        await q.edit_message_caption(caption, reply_markup=kb)


# ============================================================
# ✅ SECURE BUY SYSTEM
# ============================================================

async def shop_buy_callback(update, context):
    q = update.callback_query
    await q.answer()

    _, owner_uid, cid, price = q.data.split(":")
    price = int(price)
    user_id = str(q.from_user.id)

    # security
    if user_id != owner_uid:
        return await q.answer("⚠ You cannot buy from someone else's shop!", show_alert=True)

    users = load(USERS_FILE)
    cards = load(CARDS_FILE)
    ensure_user(users, owner_uid)

    if users[owner_uid]["credits"] < price:
        return await q.edit_message_caption("❌ Not enough credits!")

    # purchase
    users[owner_uid]["credits"] -= price
    users[owner_uid]["cards"][cid] = users[owner_uid]["cards"].get(cid, 0) + 1
    save(USERS_FILE, users)

    kb = InlineKeyboardMarkup([
        [InlineKeyboardButton("⬅ Back to Shop", callback_data=f"shop_back:{owner_uid}")]
    ])

    await q.edit_message_caption(
        f"✅ Purchased {cards[cid]['name']}!\n"
        f"💸 Remaining: {users[owner_uid]['credits']}",
        reply_markup=kb
    )


# ============================================================
# ✅ SECURE BACK BUTTON
# ============================================================

async def shop_back_callback(update, context):
    q = update.callback_query
    await q.answer()

    _, owner_uid = q.data.split(":")
    user_id = str(q.from_user.id)

    if user_id != owner_uid:
        return await q.answer("⚠ This is not your shop!", show_alert=True)

    users = load(USERS_FILE)
    ensure_user(users, owner_uid)

    username = q.from_user.first_name
    balance = users[owner_uid]["credits"]

    caption = (
        f"🛍️ {username}'s Daily Shop\n"
        f"💳 Balance: {balance} 💸\n\n"
        "Choose a rarity:"
    )

    keyboard = []
    row = []
    for rar, price in RARITY_PRICES.items():
        txt = f"{RARITY_EMOJI[rar]} : {price} 💸"
        row.append(InlineKeyboardButton(txt, callback_data=f"shop_rarity:{owner_uid}:{rar}"))
        if len(row) == 2:
            keyboard.append(row)
            row = []
    if row:
        keyboard.append(row)

    try:
        await q.edit_message_caption(caption, reply_markup=InlineKeyboardMarkup(keyboard))
    except:
        await q.edit_message_text(caption, reply_markup=InlineKeyboardMarkup(keyboard))




# ============================================================
#                  4 PERMISSION COMMANDS
# ============================================================

# ---------- /cgive : Full Access ----------
async def cgive_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.from_user.id != OWNER_ID:
        return await update.message.reply_text("❌ Only owner can use /cgive")

    if not update.message.reply_to_message:
        return await update.message.reply_text("Reply to user and type /cgive")

    target = update.message.reply_to_message.from_user
    tid = str(target.id)

    users = load(USERS_FILE)
    ensure_user(users, tid, target.first_name)
    ensure_roles(users, tid)

    users[tid]["roles"]["manage_all"] = True
    users[tid]["roles"]["addchar"] = True

    save(USERS_FILE, users)
    await update.message.reply_text(f"✅ {target.first_name} now has FULL permissions")


# ---------- /cremove : Remove Full Access ----------
async def cremove_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.from_user.id != OWNER_ID:
        return await update.message.reply_text("❌ Only owner can use /cremove")

    if not update.message.reply_to_message:
        return await update.message.reply_text("Reply to user and type /cremove")

    target = update.message.reply_to_message.from_user
    tid = str(target.id)

    users = load(USERS_FILE)
    ensure_user(users, tid)
    ensure_roles(users, tid)

    users[tid]["roles"]["manage_all"] = False
    users[tid]["roles"]["addchar"] = False

    save(USERS_FILE, users)
    await update.message.reply_text(f"❌ {target.first_name}'s access removed")


# ---------- /ugive : Only addchar/delchar ----------
async def ugive_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.from_user.id != OWNER_ID:
        return await update.message.reply_text("❌ Only owner can use /ugive")

    if not update.message.reply_to_message:
        return await update.message.reply_text("Reply to a user and type /ugive")

    target = update.message.reply_to_message.from_user
    tid = str(target.id)

    users = load(USERS_FILE)
    ensure_user(users, tid)
    ensure_roles(users, tid)

    users[tid]["roles"]["addchar"] = True

    save(USERS_FILE, users)
    await update.message.reply_text(f"✅ {target.first_name} can now use addchar/delchar")


# ---------- /uremove : Remove addchar access ----------
async def uremove_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.from_user.id != OWNER_ID:
        return await update.message.reply_text("❌ Only owner can use /uremove")

    if not update.message.reply_to_message:
        return await update.message.reply_text("Reply to user and type /uremove")

    target = update.message.reply_to_message.from_user
    tid = str(target.id)

    users = load(USERS_FILE)
    ensure_user(users, tid)
    ensure_roles(users, tid)

    users[tid]["roles"]["addchar"] = False

    save(USERS_FILE, users)
    await update.message.reply_text(f"❌ {target.first_name}'s addchar permission removed")



# ============================================================
#                      UPDATED COMMANDS
# ============================================================

# ---------- ADDCHAR ----------
async def addchar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = str(update.message.from_user.id)
    users = load(USERS_FILE)
    ensure_user(users, uid)
    ensure_roles(users, uid)

    if uid != str(OWNER_ID) and not has_role(users, uid, "addchar"):
        return await update.message.reply_text("❌ No permission to use /addchar")

    if not update.message.reply_to_message:
        return await update.message.reply_text(
            "Reply to photo/video.\nFormat:\n"
            "/addchar id,name,anime,💎 Mythic[, 👘 Kimono]"
        )

    text = update.message.text.replace("/addchar", "").strip()
    parts = [p.strip() for p in text.split(",")]

    if len(parts) < 4:
        return await update.message.reply_text("❌ Wrong format")

    cid = parts[0]
    name = parts[1]
    anime = parts[2]

    rarity_emoji = parts[3].split(" ")[0]
    rarity_name = parts[3].split(" ")[1]

    theme = parts[4] if len(parts) >= 5 else None

    msg = update.message.reply_to_message
    if msg.photo:
        file_id = msg.photo[-1].file_id
        mtype = "photo"
    elif msg.video:
        file_id = msg.video.file_id
        mtype = "video"
    else:
        return await update.message.reply_text("❌ Must reply to a photo/video")

    cards = load(CARDS_FILE)
    cleaned_name = clean_name_for_db(name)

    user = update.message.from_user
    username = user.full_name
    tag = f"<a href='tg://user?id={user.id}'>{username}</a>"
    caption = (
        f"🆔 ID: {cid}\n"
        f"👤 Name: {cleaned_name}\n"
        f"✨ Anime: {anime}\n"
        f"{rarity_emoji} Rarity: {rarity_name}\n"
    )
    if theme:
        caption += f"🎭 Theme: {theme}\n"

    caption += f"\nAdded by: {tag}"

    # Send to database channel
    if mtype == "photo":
        sent = await context.bot.send_photo(
            chat_id=DATABASE_CHANNEL_ID,
            photo=file_id,
            caption=caption,
            parse_mode="HTML"
        )
    else:
        sent = await context.bot.send_video(
            chat_id=DATABASE_CHANNEL_ID,
            video=file_id,
            caption=caption,
            parse_mode="HTML"
        )

    cards[cid] = {
        "id": cid,
        "name": name,
        "anime": anime,
        "rarity_emoji": rarity_emoji,
        "rarity_name": rarity_name,
        "theme": theme,
        "file_id": file_id,
        "type": mtype,
        "db_msg_id": sent.message_id
    }

    save(CARDS_FILE, cards)

    await update.message.reply_text(f"✅ Character added: {cid} ({name})")


# ---------- DELCHAR ----------
async def delchar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = str(update.message.from_user.id)
    users = load(USERS_FILE)
    ensure_user(users, uid)
    ensure_roles(users, uid)

    if uid != str(OWNER_ID) and not has_role(users, uid, "addchar"):
        return await update.message.reply_text("❌ No permission to use /delchar")

    if not context.args:
        return await update.message.reply_text("❌ Usage: /delchar <id>")

    cid = context.args[0]
    cards = load(CARDS_FILE)

    if cid not in cards:
        return await update.message.reply_text("❌ ID not found")

    # delete database message
    try:
        msg_id = cards[cid].get("db_msg_id")
        if msg_id:
            await context.bot.delete_message(DATABASE_CHANNEL_ID, msg_id)
    except:
        pass

    del cards[cid]
    save(CARDS_FILE, cards)

    # remove from users
    users = load(USERS_FILE)
    for u in users:
        users[u]["cards"].pop(cid, None)
    save(USERS_FILE, users)

    await update.message.reply_text("🗑 Character deleted successfully")


# ---------- ADD CARD (/add) ----------
async def give_card(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = str(update.message.from_user.id)
    users = load(USERS_FILE)
    ensure_user(users, uid)
    ensure_roles(users, uid)

    if uid != str(OWNER_ID) and not has_role(users, uid, "manage_all"):
        return await update.message.reply_text("❌ No permission to use /add")

    if not update.message.reply_to_message:
        return await update.message.reply_text("Reply to a user")

    if not context.args:
        return await update.message.reply_text("Usage: /add <id> or /add all")

    target = update.message.reply_to_message.from_user
    tid = str(target.id)

    cards = load(CARDS_FILE)
    ensure_user(users, tid, target.first_name)

    arg = context.args[0]

    if arg == "all":
        for cid in cards:
            users[tid]["cards"][cid] = users[tid]["cards"].get(cid, 0) + 1
        save(USERS_FILE, users)
        return await update.message.reply_text("🎉 All characters added!")

    if arg not in cards:
        return await update.message.reply_text("❌ Invalid ID.")

    users[tid]["cards"][arg] = users[tid]["cards"].get(arg, 0) + 1
    save(USERS_FILE, users)

    await update.message.reply_text("🎉 Character added.")


# ---------- DEL CARD (/del) ----------
async def remove_card(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = str(update.message.from_user.id)
    users = load(USERS_FILE)
    ensure_user(users, uid)
    ensure_roles(users, uid)

    if uid != str(OWNER_ID) and not has_role(users, uid, "manage_all"):
        return await update.message.reply_text("❌ No permission to use /del")

    if not update.message.reply_to_message:
        return await update.message.reply_text("Reply to a user.")

    if not context.args:
        return await update.message.reply_text("Usage: /del <id> or /del all")

    target = update.message.reply_to_message.from_user
    tid = str(target.id)
    ensure_user(users, tid)

    arg = context.args[0]

    if arg == "all":
        users[tid]["cards"] = {}
        save(USERS_FILE, users)
        return await update.message.reply_text("🗑 All characters removed")

    if arg not in users[tid]["cards"]:
        return await update.message.reply_text("❌ User doesn't own this character")

    users[tid]["cards"][arg] -= 1
    if users[tid]["cards"][arg] <= 0:
        del users[tid]["cards"][arg]

    save(USERS_FILE, users)
    await update.message.reply_text("🗑 Character removed")



# ---------- ADD CREDITS ----------
async def cadd_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = str(update.message.from_user.id)
    users = load(USERS_FILE)
    ensure_user(users, uid)
    ensure_roles(users, uid)

    if uid != str(OWNER_ID) and not has_role(users, uid, "manage_all"):
        return await update.message.reply_text("❌ No permission to use /cadd")

    if not update.message.reply_to_message:
        return await update.message.reply_text("Reply to user")

    if not context.args:
        return await update.message.reply_text("Usage: /cadd <amount>")

    try:
        amount = int(context.args[0])
    except:
        return await update.message.reply_text("Enter valid number")

    target = update.message.reply_to_message.from_user
    tid = str(target.id)

    ensure_user(users, tid)

    users[tid]["credits"] += amount
    save(USERS_FILE, users)

    await update.message.reply_text(f"💸 {amount} credits added")



# ---------- REMOVE CREDITS ----------
async def cdel_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = str(update.message.from_user.id)
    users = load(USERS_FILE)
    ensure_user(users, uid)
    ensure_roles(users, uid)

    if uid != str(OWNER_ID) and not has_role(users, uid, "manage_all"):
        return await update.message.reply_text("❌ No permission to use /cdel")

    if not update.message.reply_to_message:
        return await update.message.reply_text("Reply to user")

    try:
        amount = int(context.args[0])
    except:
        return await update.message.reply_text("Enter valid number")

    target = update.message.reply_to_message.from_user
    tid = str(target.id)

    ensure_user(users, tid)

    users[tid]["credits"] = max(0, users[tid]["credits"] - amount)
    save(USERS_FILE, users)

    await update.message.reply_text(f"💸 {amount} credits removed")



# ============================================================
#                   UPDATED SETTIME COMMAND
# ============================================================

async def settime_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):

    if not is_group(update):
        return await update.message.reply_text("❌ Group only command")

    uid = str(update.message.from_user.id)
    users = load(USERS_FILE)
    ensure_user(users, uid)
    ensure_roles(users, uid)

    if not context.args:
        return await update.message.reply_text("Usage: /settime <messages>")

    try:
        new_interval = int(context.args[0])
    except:
        return await update.message.reply_text("❌ Enter valid number")

    # Owner or manage_all can set ANYTHING
    if uid != str(OWNER_ID) and not has_role(users, uid, "manage_all"):
        return await update.message.reply_text("❌ You don't have permission.")

    spawns = load_spawns()
    chat_id = str(update.effective_chat.id)

    if chat_id not in spawns:
        spawns[chat_id] = {
            "msg_count": 0,
            "spawn_interval": 100,
            "active_spawn": None,
            "expire_count": 0
        }

    spawns[chat_id]["spawn_interval"] = new_interval
    save_spawns(spawns)

    await update.message.reply_text(
        f"⏱ Spawn interval updated: {new_interval} messages"
    )

# ====================== TRANSFER COMMAND =========================

# Start transfer request (owner only)
async def transfer_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user

    if user.id != OWNER_ID:
        return await update.message.reply_text("❌ Only owner can use /transfer")

    if len(context.args) != 2:
        return await update.message.reply_text("❌ Usage:\n/transfer <from_id> <to_id>")

    from_id = context.args[0]
    to_id = context.args[1]

    users = load(USERS_FILE)

    if from_id not in users:
        return await update.message.reply_text("❌ Source user not found")

    if to_id not in users:
        return await update.message.reply_text("❌ Target user not found")

    from_name = users[from_id].get("name", "User")
    to_name = users[to_id].get("name", "User")

    # Confirmation panel
    kb = InlineKeyboardMarkup([
        [
            InlineKeyboardButton("✅ Yes, Transfer", callback_data=f"confirm_transfer:{from_id}:{to_id}"),
            InlineKeyboardButton("❌ Cancel", callback_data="transfer_cancel")
        ]
    ])

    await update.message.reply_text(
        f"⚠ Are you sure?\n\n"
        f"Transfer ALL harem characters from:\n"
        f"👤 {from_name} (ID: {from_id})\n\n"
        f"➡ to ➡\n\n"
        f"👤 {to_name} (ID: {to_id})",
        reply_markup=kb
    )



# ====================== TRANSFER CALLBACK =========================

async def transfer_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    data = q.data.split(":")

    # Cancel button
    if data[0] == "transfer_cancel":
        await q.answer()
        return await q.edit_message_text("❌ Transfer cancelled")

    # Confirmation
    if data[0] == "confirm_transfer":
        await q.answer()

        from_id = data[1]
        to_id = data[2]

        users = load(USERS_FILE)

        if from_id not in users or to_id not in users:
            return await q.edit_message_text("❌ User data missing!")

        # Move all cards
        from_cards = users[from_id].get("cards", {})
        to_cards = users[to_id].get("cards", {})

        for cid, amt in from_cards.items():
            to_cards[cid] = to_cards.get(cid, 0) + amt

        users[to_id]["cards"] = to_cards
        users[from_id]["cards"] = {}   # empty source

        save(USERS_FILE, users)

        await q.edit_message_text(
            f"✅ Transfer SUCCESSFUL!\n\n"
            f"All harem characters moved from {users[from_id]['name']} → {users[to_id]['name']}."
        )
        
# ---------- UPDATE MEDIA ----------
async def update_card_media(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user

    if user.id != OWNER_ID:
        return await update.message.reply_text("❌ Only owner can use /update")

    if not update.message.reply_to_message:
        return await update.message.reply_text("Reply to NEW image/video.\nUsage: /update <id>")

    if not context.args:
        return await update.message.reply_text("❌ Usage: /update <id>")

    cid = context.args[0]
    cards = load(CARDS_FILE)

    if cid not in cards:
        return await update.message.reply_text("❌ This ID does not exist")

    reply = update.message.reply_to_message

    if reply.photo:
        file_id = reply.photo[-1].file_id
        mtype = "photo"
    elif reply.video:
        file_id = reply.video.file_id
        mtype = "video"
    else:
        return await update.message.reply_text("❌ Reply must contain photo or video")

    msg_id = cards[cid].get("db_msg_id")

    user = update.message.from_user
    username = user.full_name
    tag = f"<a href='tg://user?id={user.id}'>{username}</a>"
    caption = (
        f"🆔 ID: {cid}\n"
        f"👤 Name: {cards[cid]['name']}\n"
        f"🎬 Anime: {cards[cid]['anime']}\n"
        f"{cards[cid]['rarity_emoji']} Rarity: {cards[cid]['rarity_name']}\n"
    )
    if cards[cid].get("theme"):
        caption += f"🎭 Theme: {cards[cid]['theme']}\n"

    caption += f"\nUpdated by: {tag}"

    try:
        if mtype == "photo":
            await context.bot.edit_message_media(
                chat_id=DATABASE_CHANNEL_ID,
                message_id=msg_id,
                media=InputMediaPhoto(file_id, caption=caption, parse_mode="HTML")
            )
        else:
            await context.bot.edit_message_media(
                chat_id=DATABASE_CHANNEL_ID,
                message_id=msg_id,
                media=InputMediaVideo(file_id, caption=caption, parse_mode="HTML")
            )
    except Exception as e:
        return await update.message.reply_text(f"❌ Failed to update media: {e}")

    cards[cid]["file_id"] = file_id
    cards[cid]["type"] = mtype
    save(CARDS_FILE, cards)

    await update.message.reply_text(f"✅ Updated media for ID {cid}")
    
# ================= /simage (Owner sets shop homepage image/video) =================
async def set_shop_image(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user

    if user.id != OWNER_ID:
        await update.message.reply_text("❌ Only the owner can use /simage")
        return

    if not update.message.reply_to_message:
        await update.message.reply_text("❌ Reply to a photo/video.\nUsage: /simage")
        return

    reply = update.message.reply_to_message

    if reply.photo:
        file_id = reply.photo[-1].file_id
        mtype = "photo"
    elif reply.video:
        file_id = reply.video.file_id
        mtype = "video"
    else:
        await update.message.reply_text("❌ Reply must contain a photo or video")
        return

    data = {"file_id": file_id, "type": mtype}
    save_shop_image(data)

    await update.message.reply_text("✅ Shop homepage image/video updated!")


# ========================= /dice COMMAND (12 hours, 10 uses) =========================

import time

# Dice reward mapping
DICE_REWARDS = {
    1: 0,
    2: 1,
    3: 3,
    4: 5,
    5: 7,
    6: 10
}

# English messages for each dice roll
DICE_MESSAGES = {
    1: "😢 Unlucky! You got nothing...",
    2: "🙂 Not bad! You earned a little",
    3: "😎 Nice roll! You gained some credits",
    4: "🔥 Great roll! That was impressive!",
    5: "⭐ Amazing! Your luck is strong today!",
    6: "🎉 JACKPOT! Incredible roll!"
}

async def dice_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message:
        return

    uid = str(update.message.from_user.id)
    users = load(USERS_FILE)
    ensure_user(users, uid)

    # Ensure dice data
    users[uid].setdefault("dice_used", 0)
    users[uid].setdefault("dice_reset", 0)

    now = time.time()

    # Reset every 12 hours
    if now - users[uid]["dice_reset"] >= 12 * 3600:
        users[uid]["dice_used"] = 0
        users[uid]["dice_reset"] = now

    # Check limit
    if users[uid]["dice_used"] >= 10:
        remaining_seconds = users[uid]["dice_reset"] + 12 * 3600 - now
        if remaining_seconds < 0:
            remaining_seconds = 0

        hrs = int(remaining_seconds // 3600)
        mins = int((remaining_seconds % 3600) // 60)
        secs = int(remaining_seconds % 60)

        await update.message.reply_text(
            f"⛔ You already used all 10 dice rolls!\n"
            f"⏳ Resets in {hrs}h : {mins}m : {secs}s"
        )
        return

    # Roll dice
    dice_msg = await update.message.reply_dice(emoji="🎲")
    value = dice_msg.dice.value  # 1–6

    reward = DICE_REWARDS[value]
    msg = DICE_MESSAGES[value]

    # Apply reward
    users[uid]["dice_used"] += 1
    users[uid]["credits"] += reward
    save(USERS_FILE, users)

    # Reply with result
    await update.message.reply_text(
        f"{msg}\n\n"
        f"🎲 Roll Result: {value}\n"
        f"💸 Reward: {reward} credits\n"
        f"🎯 Remaining Uses: {10 - users[uid]['dice_used']} / 10"
    )
    
# ======================= /top =======================
from telegram import InlineKeyboardButton, InlineKeyboardMarkup

def get_top_characters(users):
    data = []
    for uid, info in users.items():
        count = sum(info.get("cards", {}).values())
        data.append((uid, info.get("name", "User"), count))

    data.sort(key=lambda x: x[2], reverse=True)
    return data[:10]


def get_top_credits(users):
    data = []
    for uid, info in users.items():
        credits = info.get("credits", 0)
        data.append((uid, info.get("name", "User"), credits))

    data.sort(key=lambda x: x[2], reverse=True)
    return data[:10]


async def top_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    users = load(USERS_FILE)

    top_list = get_top_characters(users)

    text = "🏆 <b>Top 10 Harem Kings</b>\n\n"
    rank = 1

    for uid, name, count in top_list:
        tag = f"<a href='tg://user?id={uid}'>{name}</a>"
        text += f"{rank}. {tag} — <b>{count} chars</b>\n"
        rank += 1

    kb = InlineKeyboardMarkup([
        [InlineKeyboardButton("🏅 Characters", callback_data="top_chars"),
         InlineKeyboardButton("💰 Credits", callback_data="top_credits")]
    ])

    await update.message.reply_text(text, parse_mode="HTML", reply_markup=kb)


# ======================= CALLBACK HANDLER =======================

async def top_buttons_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    users = load(USERS_FILE)

    if query.data == "top_chars":
        top_list = get_top_characters(users)

        text = "🏆 <b>Top 10 Harem Kings</b>\n\n"
        rank = 1
        for uid, name, count in top_list:
            tag = f"<a href='tg://user?id={uid}'>{name}</a>"
            text += f"{rank}. {tag} — <b>{count} chars</b>\n"
            rank += 1

    elif query.data == "top_credits":
        top_list = get_top_credits(users)

        text = "💰 <b>Top 10 Richest Players</b>\n\n"
        rank = 1
        for uid, name, credit in top_list:
            tag = f"<a href='tg://user?id={uid}'>{name}</a>"
            text += f"{rank}. {tag} — <b>{credit} credits</b>\n"
            rank += 1

    kb = InlineKeyboardMarkup([
        [InlineKeyboardButton("🏅 Characters", callback_data="top_chars"),
         InlineKeyboardButton("💰 Credits", callback_data="top_credits")]
    ])

    await query.edit_message_text(text, parse_mode="HTML", reply_markup=kb)
    
    
# ======================= /list =======================

async def list_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    cards = load(CARDS_FILE)

    if not cards:
        await update.message.reply_text("❌ No characters found in the bot")
        return

    rarity_count = {}

    # Count characters per rarity
    for cid, ch in cards.items():
        rarity = ch.get("rarity_name", "Unknown")
        emoji = ch.get("rarity_emoji", "❔")
        key = f"{emoji} {rarity}"
        rarity_count[key] = rarity_count.get(key, 0) + 1

    # Sort nicely
    sorted_list = sorted(rarity_count.items(), key=lambda x: x[0])

    text = "📜 <b>Character Rarity List</b>\n\n"
    for rarity, count in sorted_list:
        text += f"{rarity}: <b>{count}</b>\n"

    await update.message.reply_text(text, parse_mode="HTML")    
    
# ---------------------- /help COMMAND ----------------------

async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "📘 Bot Command Guide\n"
        "Here are all available commands and what they do:\n\n"

        "❤️ Character & Claim System\n"
        "• `/crush` — Claim the character that spawns in the group\n"
        "• `/claim` — Receive a random character instantly\n"
        "• `/harem` — View your full character collection\n"
        "• `/fav` — Set your favourite character in your harem\n\n"

        "🛒 Shop & Economy\n"
        "• `/shop` — Buy characters from the daily shop\n"
        "• `/daily` — Claim free daily credits\n"
        "• `/weekly` — Receive weekly bonus credits\n"
        "• `/balance` — Check your credit balance\n"
        "• `/pay` — Send credits to another user\n"
        "• `/dice` — Roll a dice to earn credits\n\n"

        "🔍 Search System\n"
        "• `/find <id>` — Find a character using its ID\n"
        "• `/cfind <name>` — Search characters by name\n"
        "• `/afind <anime>` — Search characters by anime name\n\n"

        "🔄 Trading & Gifting\n"
        "• `/trade` — Trade characters with other users\n"
        "• `/gift` — Gift a character to someone\n\n"

        "📊 Modes & Sorting\n"
        "• `/hmode` — Sort your harem by rarity\n"
        "• `/cmode` — Sort your harem by character name\n"
        "• `/amode` — Sort your harem by anime name\n\n"

        "🏆 Leaderboard & Info\n"
        "• `/top` — View the server leaderboard\n"
        "• `/list` — See how many characters exist in each rarit.\n\n"

        "✨ Enjoy collecting and growing your harem!"
    )

    await update.message.reply_text(text, parse_mode="Markdown") 

#----------------/gen---------------------

def generate_code():
    part = lambda: ''.join(random.choices(string.ascii_uppercase + string.digits, k=4))
    return f"{part()}-{part()}-{part()}"

async def gen_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    uid = update.message.from_user.id

    if uid != OWNER_ID:
        return await update.message.reply_text("❌ Only the owner can generate redeem codes!")

    if len(context.args) < 2:
        return await update.message.reply_text("❌ Use: /gen <id> <uses>")

    cid = context.args[0]
    try:
        uses = int(context.args[1])
    except:
        return await update.message.reply_text("❌ Uses must be a number")

    cards = load(CARDS_FILE)
    if cid not in cards:
        return await update.message.reply_text("❌ Character ID not found")

    redeem = load_redeem()

    code = generate_code()

    redeem[code] = {
        "char_id": cid,
        "uses_left": uses
    }

    save_redeem(redeem)

    ch = cards[cid]

    caption = (
        f"🎫 Redeem Code Generated!\n\n"
        f"📌 𝘾𝙊𝘿𝙀 : `{code}`\n"
        f"🆔 𝙄𝘿: {cid}\n"
        f"🏷 𝙉𝘼𝙈𝙀 : {ch['name']}\n"
        f"✨ 𝘼𝙉𝙄𝙈𝙀 : {ch['anime']}\n"
        f"⭐ 𝙐𝙎𝙀𝙎 𝘼𝙑𝘼𝙄𝙇𝘼𝘽𝙇𝙀 : {uses}\n\n"
        f"Users can redeem using:\n`/redeem {code}`"
    )

    if ch.get("type") == "photo":
        await update.message.reply_photo(ch["file_id"], caption=caption, parse_mode="Markdown")
    else:
        await update.message.reply_video(ch["file_id"], caption=caption, parse_mode="Markdown")

#--------------/redeem----------------

async def redeem_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        return await update.message.reply_text("❌ Use: /redeem <code>")

    code = context.args[0].strip().upper()
    uid = str(update.message.from_user.id)

    redeem = load_redeem()
    users = load(USERS_FILE)
    cards = load(CARDS_FILE)

    ensure_user(users, uid)

    if code not in redeem:
        return await update.message.reply_text("❌ Invalid or expired redeem code")

    info = redeem[code]
    cid = info["char_id"]

    if info["uses_left"] <= 0:
        return await update.message.reply_text("❌ This code has no uses left")

    # ---- ONE USER CAN USE A CODE ONLY ONCE ----
    used = users[uid].get("redeemed_codes", [])
    if code in used:
        return await update.message.reply_text("❌ You have already redeemed this code once!")

    # Redeem
    users[uid]["cards"][cid] = users[uid]["cards"].get(cid, 0) + 1
    info["uses_left"] -= 1

    used.append(code)
    users[uid]["redeemed_codes"] = used

    save(USERS_FILE, users)
    save_redeem(redeem)

    ch = cards[cid]

    caption = (
        f"🎉 Redeemed Successfully!\n\n"
        f"🏷 𝙉𝘼𝙈𝙀 : {ch['name']}\n"
        f"✨ 𝘼𝙉𝙄𝙈𝙀 : {ch['anime']}\n"
        f"🆔 𝙄𝘿 : {cid}\n"
        f"⭐ 𝙍𝙀𝙈𝘼𝙄𝙉𝙄𝙉𝙂 𝘾𝙊𝘿𝙀 𝙐𝙎𝙀𝙎 : {info['uses_left']}"
    )

    if ch.get("type") == "photo":
        await update.message.reply_photo(ch["file_id"], caption=caption)
    else:
        await update.message.reply_video(ch["file_id"], caption=caption)     
                                    
# ------------ /start ------------
async def start_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    media = load_start_media()

    welcome = (
        "✨ Welcome to Crush Bot!\n"
        "Your anime character collection adventure starts now.\n\n"
        "For full command list, use /help"
    )

    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton("🌐 Join Main GC", url="https://t.me/crush_main_group")],
        [InlineKeyboardButton("📣 Updates Channel", url="https://t.me/crush_update")],
        [InlineKeyboardButton("🗂 Database Channel", url="https://t.me/+0PJzGhgv9cY4ZWFl")],
    ])

    # if start image/video exists → send it
    if media["file_id"]:
        if media["type"] == "photo":
            await update.message.reply_photo(
                media["file_id"],
                caption=welcome,
                reply_markup=keyboard
            )
        else:
            await update.message.reply_video(
                media["file_id"],
                caption=welcome,
                reply_markup=keyboard
            )
    else:
        # no image => normal text
        await update.message.reply_text(welcome, reply_markup=keyboard)

# ------------ /startimage ------------
async def startimage_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user

    if user.id != OWNER_ID:
        return await update.message.reply_text("❌ Only owner can set start image")

    if not update.message.reply_to_message:
        return await update.message.reply_text("Reply to a photo/video to set it as start media.")

    reply = update.message.reply_to_message

    # detect type
    if reply.photo:
        file_id = reply.photo[-1].file_id
        mtype = "photo"
    elif reply.video:
        file_id = reply.video.file_id
        mtype = "video"
    else:
        return await update.message.reply_text("❌ Reply must contain photo or video")

    # save
    save_start_media({
        "file_id": file_id,
        "type": mtype
    })

    await update.message.reply_text("✅ Start image/video updated successfully!")

# ---------------- MAIN ----------------
from telegram.ext import MessageHandler, filters   # <-- IMPORTANT (TOP)

def main():
    app = ApplicationBuilder().token(TOKEN).build()

    # --- normal commands ---
    app.add_handler(CommandHandler("startimage", startimage_cmd))
    app.add_handler(CommandHandler("start", start_cmd))
    app.add_handler(CommandHandler("claim", claim_cmd))
    app.add_handler(CommandHandler("addchar", addchar))
    app.add_handler(CommandHandler("delchar", delchar))
    app.add_handler(CommandHandler("char", char_cmd))
    app.add_handler(CommandHandler("add", give_card))
    app.add_handler(CommandHandler("del", remove_card))
    app.add_handler(CommandHandler("fav", fav_cmd))
    app.add_handler(CommandHandler("help", help_cmd))
    # --- callback handlers ---
    app.add_handler(CallbackQueryHandler(fav_confirm_cb, pattern="^fav_confirm:"))
    

    app.add_handler(CallbackQueryHandler(collection_cb, pattern="^collection_"))
    app.add_handler(CallbackQueryHandler(collection_cb, pattern="^collection_nav:"))
    app.add_handler(CallbackQueryHandler(collection_cb, pattern="^collection_menu"))

    app.add_handler(InlineQueryHandler(inline_query_handler))

    # --- gift & trade ---
    app.add_handler(CommandHandler("gift", gift_cmd))
    app.add_handler(CallbackQueryHandler(gift_confirm_callback, pattern="giftconfirm"))
    app.add_handler(CallbackQueryHandler(gift_cancel_callback, pattern="giftcancel"))

    app.add_handler(CommandHandler("trade", trade_cmd))
    app.add_handler(CallbackQueryHandler(trade_callback, pattern="tradeacc"))
    app.add_handler(CallbackQueryHandler(trade_cancel_callback, pattern="tradecancel"))

    app.add_handler(CommandHandler("find", find_cmd))
    app.add_handler(CommandHandler("cfind", cfind_cmd))
    app.add_handler(CallbackQueryHandler(cfind_callback, pattern="^cfind_"))

    app.add_handler(CommandHandler("afind", afind_cmd))
    app.add_handler(CallbackQueryHandler(afind_callback, pattern="^afind_"))

    # 2️⃣ crush and settime (must come AFTER message handler)
    app.add_handler(CommandHandler("crush", crush_cmd))
    app.add_handler(CommandHandler("settime", settime_cmd))
    app.add_handler(CommandHandler("cadd", cadd_cmd))
    app.add_handler(CommandHandler("cdel", cdel_cmd))
    app.add_handler(CommandHandler("balance", balance_cmd))
    app.add_handler(CommandHandler("daily", daily_cmd))
    app.add_handler(CommandHandler("weekly", weekly_cmd))
    app.add_handler(CommandHandler("pay", pay_cmd))
    app.add_handler(CommandHandler("shop", shop_cmd))
    app.add_handler(CallbackQueryHandler(shop_rarity_callback, pattern="^shop_rarity"))
    app.add_handler(CallbackQueryHandler(shop_buy_callback, pattern="^shop_buy"))
    app.add_handler(CallbackQueryHandler(shop_back_callback, pattern="^shop_back"))
    app.add_handler(CommandHandler("cgive", cgive_cmd))
    app.add_handler(CommandHandler("cremove", cremove_cmd))
    app.add_handler(CommandHandler("ugive", ugive_cmd))
    app.add_handler(CommandHandler("uremove", uremove_cmd))
    app.add_handler(CommandHandler("transfer", transfer_cmd))
    app.add_handler(CallbackQueryHandler(transfer_callback, pattern="^confirm_transfer"))
    app.add_handler(CallbackQueryHandler(transfer_callback, pattern="^transfer_cancel$"))
    app.add_handler(CommandHandler("update", update_card_media))
    app.add_handler(CommandHandler("simage", set_shop_image))
    
 # ========================= HANDLERS =========================

    app.add_handler(CommandHandler("hmode", hmode_cmd))
    app.add_handler(CallbackQueryHandler(hmode_callback, pattern="^hmode_"))

    app.add_handler(CommandHandler("cmode", cmode_cmd))
    app.add_handler(CommandHandler("amode", amode_cmd))

    app.add_handler(CommandHandler("harem", harem_cmd))
    app.add_handler(CallbackQueryHandler(harem_page_cb, pattern="^harem:"))
    app.add_handler(CallbackQueryHandler(harem_join_check, pattern="check_harem_join"))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, message_counter))
    app.add_handler(CommandHandler("nowspawn", nowspawn_cmd))
    app.add_handler(CommandHandler("dice", dice_cmd))

    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, message_counter))
    app.add_handler(CommandHandler("top", top_cmd))
    app.add_handler(CallbackQueryHandler(top_buttons_handler, pattern="^top_"))
    app.add_handler(CommandHandler("list", list_cmd))
    app.add_handler(CommandHandler("gen", gen_cmd))
    app.add_handler(CommandHandler("redeem", redeem_cmd))
    # -------------------------------------------------
    # IMPORTANT ORDER (must be last before run_polling)
    # -------------------------------------------------

    # 1️⃣ message counter (ALL messages except commands)
    app.add_handler(MessageHandler(filters.ALL, message_counter))

    

    print("BOT RUNNING…")
    app.run_polling()

if __name__ == "__main__":
    main()
