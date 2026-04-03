import telebot
import requests
import json
import time
import random
import string
import io
import os
from datetime import datetime, timedelta
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton, ReplyKeyboardMarkup, KeyboardButton

# ========== कॉन्फ़िगरेशन ==========
BOT_TOKEN = "8149611619:AAH2y_0Eo7GPGnBb8-l3ALQc2pWYKVwLU6M"
OWNER_ID = 8202721675

# ========== GROUP RESTRICTION ==========
ALLOWED_GROUP = "@NobitaOsintTeamm"
ALLOWED_GROUP_LINK = "https://t.me/NobitaOsintTeamm"
ALLOWED_GROUP_USERNAME = "NobitaOsintTeamm"

def is_allowed_group(message):
    if message.chat.type == 'private':
        return True
    try:
        if message.chat.username == ALLOWED_GROUP_USERNAME:
            return True
    except:
        pass
    return False

def send_group_restriction_message(message):
    text = f"""
╔══════════════════════╗
   🚫 **𝗚𝗥𝗢𝗨𝗣 𝗥𝗘𝗦𝗧𝗥𝗜𝗖𝗧𝗜𝗢𝗡** 🚫
╚══════════════════════╝

🔹 **𝗧𝗵𝗶𝘀 𝗯𝗼𝘁 𝗰𝗮𝗻 𝗼𝗻𝗹𝘆 𝗯𝗲 𝘂𝘀𝗲𝗱 𝗶𝗻 𝘁𝗵𝗲 𝗼𝗳𝗳𝗶𝗰𝗶𝗮𝗹 𝗴𝗿𝗼𝘂𝗽!**

🔗 **𝗢𝗳𝗳𝗶𝗰𝗶𝗮𝗹 𝗚𝗿𝗼𝘂𝗽:** {ALLOWED_GROUP_LINK}

👥 **𝗝𝗼𝗶𝗻 𝘁𝗵𝗲 𝗴𝗿𝗼𝘂𝗽 𝘁𝗼 𝘂𝘀𝗲 𝘁𝗵𝗶𝘀 𝗯𝗼𝘁**
"""
    bot.reply_to(message, text, parse_mode="Markdown")

# ========== चैनल स्टोरेज ==========
CHANNELS_FILE = "channels.json"

def load_channels():
    if os.path.exists(CHANNELS_FILE):
        try:
            with open(CHANNELS_FILE, 'r') as f:
                return json.load(f)
        except:
            return []
    return []

def save_channels(channels):
    with open(CHANNELS_FILE, 'w') as f:
        json.dump(channels, f, indent=2)

CHANNELS = load_channels()

# क्रेडिट सेटिंग्स
REFER_CREDIT = 10
NEW_USER_CREDIT = 50
PER_REQUEST_COST = 1

# ========== बॉट लॉक सेटिंग ==========
BOT_LOCKED = False
BLOCKED_USERS = set()
REDEEM_CODES = {}

# ========== सभी APIs (key=nobita लगा दी) ==========
APIS = {
    "ifsc": "https://ft-osint-aih3.onrender.com/api/ifsc?key=nobita&ifsc={}",
    "vehicle": "https://ft-osint-aih3.onrender.com/api/vehicle?key=nobita&vehicle={}",
    "num": "https://ft-osint-aih3.onrender.com/api/number?key=nobita&num={}",
    "upi": "https://ft-osint-aih3.onrender.com/api/upi?key=nobita&upi={}",
    "tg": "https://api.subhxcosmo.in/api?key=ITACHI&type=tg&term={}",
    "aadhar": "https://ft-osint-aih3.onrender.com/api/aadhar?key=ft-key-tr-ettigvhtdpo7&num={}",
    "family": "https://ayaanmods.site/family.php?key=annonymousfamily&term={}",
    "name": "https://ft-osint-aih3.onrender.com/api/name?key=nobita&name={}",
    "insta": "https://ft-osint-aih3.onrender.com/api/insta?key=nobita&username={}",
    "pin": "https://ft-osint-aih3.onrender.com/api/pincode?key=nobita&pin={}",
    "ip": "https://ft-osint-aih3.onrender.com/api/ip?key=nobita&ip={}",
    "rc": "https://ft-osint-aih3.onrender.com/api/rc?key=nobita&owner={}",
    "pan": "https://ft-osint-aih3.onrender.com/api/pan?key=nobita&pan={}",
    "pk": "https://ft-osint-aih3.onrender.com/api/pk?key=nobita&number={}",
    "git": "https://ft-osint-aih3.onrender.com/api/git?key=nobita&username={}",
    "ff": "https://ft-osint-aih3.onrender.com/api/ff?key=nobita&uid={}",
    "bgmi": "https://ft-osint-aih3.onrender.com/api/bgmi?key=nobita&uid={}"
}

bot = telebot.TeleBot(BOT_TOKEN)

# ========== डेटाबेस ==========
users_db = {}
verified_users = set()
referrals_db = {}
total_requests = 0
bot_start_time = time.time()
command_stats = {
    "ifsc": 0, "vehicle": 0, "num": 0, "upi": 0, "tg": 0,
    "aadhar": 0, "family": 0, "name": 0, "insta": 0,
    "pin": 0, "ip": 0, "rc": 0, "pan": 0, "pk": 0, "git": 0, "ff": 0, "bgmi": 0
}

admin_add_credit_temp = {}
admin_remove_credit_temp = {}

# ========== एनिमेशन मैसेज ==========
def get_animation_message():
    animations = [
        "🔍 𝗦𝗘𝗔𝗥𝗖𝗛𝗜𝗡𝗚 𝗗𝗔𝗧𝗔𝗕𝗔𝗦𝗘...",
        "📡 𝗙𝗘𝗧𝗖𝗛𝗜𝗡𝗚 𝗜𝗡𝗙𝗢𝗥𝗠𝗔𝗧𝗜𝗢𝗡...",
        "⚡ 𝗣𝗥𝗢𝗖𝗘𝗦𝗦𝗜𝗡𝗚 𝗥𝗘𝗤𝗨𝗘𝗦𝗧...",
        "🔄 𝗔𝗡𝗔𝗟𝗬𝗭𝗜𝗡𝗚 𝗗𝗔𝗧𝗔...",
        "🎯 𝗚𝗔𝗧𝗛𝗘𝗥𝗜𝗡𝗚 𝗗𝗘𝗧𝗔𝗜𝗟𝗦...",
        "🔬 𝗦𝗖𝗔𝗡𝗡𝗜𝗡𝗚 𝗥𝗘𝗖𝗢𝗥𝗗𝗦...",
        "📊 𝗖𝗢𝗠𝗣𝗜𝗟𝗜𝗡𝗚 𝗥𝗘𝗦𝗨𝗟𝗧𝗦...",
        "🚀 𝗥𝗘𝗧𝗥𝗜𝗘𝗩𝗜𝗡𝗚 𝗜𝗡𝗙𝗢...",
        "💫 𝗦𝗘𝗔𝗥𝗖𝗛𝗜𝗡𝗚...",
        "✨ 𝗙𝗘𝗧𝗖𝗛𝗜𝗡𝗚..."
    ]
    return random.choice(animations)

# ========== चैनल मेंबरशिप चेक ==========
def check_all_channels_membership(user_id):
    if not CHANNELS:
        return True, None
    for channel in CHANNELS:
        try:
            member = bot.get_chat_member(channel["username"], user_id)
            if member.status not in ['member', 'administrator', 'creator']:
                return False, channel["name"]
        except:
            return False, channel["name"]
    return True, None

def force_join_markdown():
    keyboard = InlineKeyboardMarkup(row_width=1)
    for channel in CHANNELS:
        join_btn = InlineKeyboardButton(f"🔹 𝗝𝗢𝗜𝗡 {channel['name']} 🔹", url=channel["link"])
        keyboard.add(join_btn)
    joined_btn = InlineKeyboardButton("✅ 𝗝𝗢𝗜𝗡𝗘𝗗", callback_data="verify_join")
    keyboard.add(joined_btn)
    return keyboard

# ========== वेरिफिकेशन कॉलबैक ==========
@bot.callback_query_handler(func=lambda call: call.data == "verify_join")
def verify_join_callback(call):
    user_id = call.from_user.id
    is_member, missing_channel = check_all_channels_membership(user_id)
    
    if is_member:
        verified_users.add(user_id)
        if user_id in users_db:
            users_db[user_id]["credits"] += NEW_USER_CREDIT
        else:
            referred_by = referrals_db.get(user_id)
            credits = NEW_USER_CREDIT
            if referred_by and referred_by in users_db and referred_by != user_id:
                users_db[referred_by]["credits"] += REFER_CREDIT
                users_db[referred_by]["referrals"] += 1
                credits += REFER_CREDIT
            users_db[user_id] = {
                "name": call.from_user.first_name,
                "username": call.from_user.username,
                "joined": time.time(),
                "requests": 0,
                "credits": credits,
                "referrals": 0
            }
        
        bot.answer_callback_query(call.id, "✅ Joined! Starting bot...")
        user_name = call.from_user.first_name
        
        welcome_text = f"""
╔══════════════════════╗
     🎉 𝗪𝗘𝗟𝗖𝗢𝗠𝗘 𝗕𝗥𝗢𝗧𝗛𝗘𝗥 🎉
╚══════════════════════╝

🔹 𝗨𝗦𝗘𝗥: `{user_name}`
🔹 𝗜𝗗: `{user_id}`
🔹 𝗦𝗧𝗔𝗧𝗨𝗦: 𝗩𝗘𝗥𝗜𝗙𝗜𝗘𝗗 𝗠𝗘𝗠𝗕𝗘𝗥
🔹 𝗖𝗥𝗘𝗗𝗜𝗧𝗦: `{users_db[user_id]['credits']}`

━━━━━━━━━━━━━━━━━━━━━
𝗢𝗦𝗜𝗡𝗧 𝗖𝗢𝗠𝗠𝗔𝗡𝗗𝗦 : 👀
━━━━━━━━━━━━━━━━━━━━━

📱 /num `𝗫𝗫𝗫𝗫𝗫𝗫𝗫`  [ 𝗡𝗨𝗠𝗕𝗘𝗥 𝗜𝗡𝗙𝗢 ]
🏦 /ifsc `𝗫𝗫𝗫𝗫𝗫𝗫𝗫` [ 𝗕𝗔𝗡𝗞 𝗜𝗡𝗙𝗢 ]
🚗 /vehicle `𝗫𝗫𝗫𝗫𝗫𝗫`  [ 𝗩𝗘𝗛𝗜𝗖𝗟𝗘 𝗜𝗡𝗙𝗢 ]
💳 /upi `𝗫𝗫𝗫𝗫𝗫𝗫𝗫`   [ 𝗨𝗣𝗜 𝗜𝗡𝗙𝗢 ]
👤 /tg `𝗜𝗗` [ 𝗧𝗘𝗟𝗘𝗚𝗥𝗔𝗠 𝗨𝗦𝗘𝗥 𝗜𝗡𝗙𝗢 ]
🔍 /name `𝗡𝗮𝗺𝗲` [ 𝗡𝗔𝗠𝗘 𝗧𝗢 𝗜𝗡𝗙𝗢 ]
📷 /insta `@username` [ 𝗜𝗡𝗦𝗧𝗔𝗚𝗥𝗔𝗠 𝗜𝗡𝗙𝗢 ]
🆔 /aadhar `𝗫𝗫𝗫𝗫𝗫𝗫𝗫` [ 𝗔𝗔𝗗𝗛𝗔𝗔𝗥 𝗜𝗡𝗙𝗢 ]
👨‍👩‍👧 /family `𝗫𝗫𝗫𝗫𝗫𝗫𝗫` [ 𝗙𝗔𝗠𝗜𝗟𝗬 𝗜𝗡𝗙𝗢 ]
📮 /pin `110001` [ 𝗣𝗜𝗡𝗖𝗢𝗗𝗘 𝗜𝗡𝗙𝗢 ]
🌐 /ip `8.8.8.8` [ 𝗜𝗣 𝗜𝗡𝗙𝗢 ]
🚗 /rc `HR26EV0001` [ 𝗥𝗖 𝗜𝗡𝗙𝗢 ]
🆔 /pan `AXDPR2606K` [ 𝗣𝗔𝗡 𝗜𝗡𝗙𝗢 ]
📞 /pk `03001234567` [ 𝗣𝗔𝗞 𝗡𝗨𝗠𝗕𝗘𝗥 ]
🐙 /git `octocat` [ 𝗚𝗜𝗧𝗛𝗨𝗕 𝗜𝗡𝗙𝗢 ]
🎮 /ff `123456789` [ 𝗙𝗥𝗘𝗘 𝗙𝗜𝗥𝗘 𝗜𝗡𝗙𝗢 ]
🎯 /bgmi `5121439477` [ 𝗕𝗚𝗠𝗜 𝗜𝗡𝗙𝗢 ]
"""
        bot.edit_message_text(welcome_text, call.message.chat.id, call.message.message_id, parse_mode="Markdown", reply_markup=welcome_inline_keyboard(user_id))
    else:
        bot.answer_callback_query(call.id, f"❌ 𝗕𝗵𝗮𝗶 𝗖𝗵𝗮𝗻𝗻𝗲𝗹 𝗝𝗼𝗶𝗻 𝗡𝗵𝗶 𝗞𝗿𝗮 𝗧𝘂𝗻𝗲 !\n\n𝟭️⃣ 𝗖𝗟𝗜𝗖𝗞 𝗝𝗢𝗜𝗡 𝗖𝗛𝗔𝗡𝗡𝗘𝗟\n𝟮️⃣ 𝗝𝗢𝗜𝗡 𝗧𝗛𝗘 𝗖𝗛𝗔𝗡𝗡𝗘𝗟\n𝟯️⃣ 𝗖𝗟𝗜𝗖𝗞 𝗝𝗢𝗜𝗡𝗘𝗗", show_alert=True)

# ========== वेलकम पेज के लिए इनलाइन बटन ==========
def welcome_inline_keyboard(user_id):
    keyboard = InlineKeyboardMarkup(row_width=2)
    balance_btn = InlineKeyboardButton("💰 𝗕𝗔𝗟𝗔𝗡𝗖𝗘", callback_data=f"balance_{user_id}")
    refer_btn = InlineKeyboardButton("👥 𝗥𝗘𝗙𝗘𝗥 & 𝗘𝗔𝗥𝗡", callback_data=f"refer_{user_id}")
    redeem_btn = InlineKeyboardButton("🎟️ 𝗥𝗘𝗗𝗘𝗘𝗠 𝗖𝗢𝗗𝗘", callback_data=f"redeem_{user_id}")
    owner_btn = InlineKeyboardButton("👑 𝗖𝗢𝗡𝗧𝗔𝗖𝗧 𝗢𝗪𝗡𝗘𝗥", url=f"tg://user?id={OWNER_ID}")
    keyboard.add(balance_btn, refer_btn)
    keyboard.add(redeem_btn, owner_btn)
    return keyboard

# ========== एडमिन पैनल कीबोर्ड ==========
def admin_panel_keyboard():
    global BOT_LOCKED
    keyboard = InlineKeyboardMarkup(row_width=2)
    btn1 = InlineKeyboardButton("📊 𝗦𝗧𝗔𝗧𝗦", callback_data="admin_stats")
    btn2 = InlineKeyboardButton("👥 𝗨𝗦𝗘𝗥𝗦", callback_data="admin_users")
    btn3 = InlineKeyboardButton("📈 𝗖𝗢𝗠𝗠𝗔𝗡𝗗𝗦", callback_data="admin_commands")
    btn4 = InlineKeyboardButton("⏱️ 𝗨𝗣𝗧𝗜𝗠𝗘", callback_data="admin_uptime")
    btn5 = InlineKeyboardButton("📨 𝗕𝗥𝗢𝗔𝗗𝗖𝗔𝗦𝗧", callback_data="admin_broadcast")
    btn6 = InlineKeyboardButton("✅ 𝗩𝗘𝗥𝗜𝗙𝗜𝗘𝗗", callback_data="admin_verified")
    btn7 = InlineKeyboardButton("💰 𝗖𝗥𝗘𝗗𝗜𝗧𝗦", callback_data="admin_credits")
    btn8 = InlineKeyboardButton("🎟️ 𝗚𝗘𝗡 𝗖𝗢𝗗𝗘", callback_data="admin_gencode")
    btn9 = InlineKeyboardButton("📜 𝗔𝗟𝗟 𝗖𝗢𝗗𝗘𝗦", callback_data="admin_all_codes")
    btn10 = InlineKeyboardButton("➕ 𝗔𝗗𝗗 𝗖𝗥𝗘𝗗𝗜𝗧", callback_data="admin_add_credit")
    btn11 = InlineKeyboardButton("➖ 𝗥𝗘𝗠𝗢𝗩𝗘 𝗖𝗥𝗘𝗗𝗜𝗧", callback_data="admin_remove_credit")
    btn12 = InlineKeyboardButton("🔍 𝗦𝗘𝗔𝗥𝗖𝗛 𝗨𝗦𝗘𝗥", callback_data="admin_search_user")
    btn13 = InlineKeyboardButton("🚫 𝗕𝗟𝗢𝗖𝗞 𝗨𝗦𝗘𝗥", callback_data="admin_block_user")
    btn14 = InlineKeyboardButton("🔓 𝗨𝗡𝗕𝗟𝗢𝗖𝗞", callback_data="admin_unblock_user")
    btn15 = InlineKeyboardButton("➕ 𝗔𝗗𝗗 𝗖𝗛𝗔𝗡𝗡𝗘𝗟", callback_data="admin_add_channel")
    btn16 = InlineKeyboardButton("📋 𝗟𝗜𝗦𝗧 𝗖𝗛𝗔𝗡𝗡𝗘𝗟𝗦", callback_data="admin_list_channels")
    if BOT_LOCKED:
        btn17 = InlineKeyboardButton("🔓 𝗨𝗡𝗟𝗢𝗖𝗞 𝗕𝗢𝗧", callback_data="admin_unlock")
    else:
        btn17 = InlineKeyboardButton("🔒 𝗟𝗢𝗖𝗞 𝗕𝗢𝗧", callback_data="admin_lock")
    btn18 = InlineKeyboardButton("🔙 𝗕𝗔𝗖𝗞", callback_data="admin_back")
    
    keyboard.add(btn1, btn2, btn3, btn4)
    keyboard.add(btn5, btn6, btn7, btn8)
    keyboard.add(btn9, btn10, btn11, btn12)
    keyboard.add(btn13, btn14, btn15, btn16)
    keyboard.add(btn17, btn18)
    return keyboard

# ========== स्टार्ट कमांड ==========
@bot.message_handler(commands=['start'])
def send_welcome(message):
    global BOT_LOCKED
    
    if not is_allowed_group(message):
        send_group_restriction_message(message)
        return
    
    user_id = message.from_user.id
    user_name = message.from_user.first_name
    args = message.text.split()
    
    if user_id in BLOCKED_USERS and user_id != OWNER_ID:
        bot.reply_to(message, "🚫 **𝗬𝗼𝘂 𝗵𝗮𝘃𝗲 𝗯𝗲𝗲𝗻 𝗕𝗟𝗢𝗖𝗞𝗘𝗗 𝗳𝗿𝗼𝗺 𝘂𝘀𝗶𝗻𝗴 𝘁𝗵𝗶𝘀 𝗯𝗼𝘁!**")
        return
    
    if BOT_LOCKED and user_id != OWNER_ID:
        bot.reply_to(message, "🔒 **𝗕𝗼𝘁 𝗶𝘀 𝗰𝘂𝗿𝗿𝗲𝗻𝘁𝗹𝘆 𝗟𝗢𝗖𝗞𝗘𝗗 𝗯𝘆 𝗼𝘄𝗻𝗲𝗿!**")
        return
    
    if len(args) > 1 and args[1].startswith('ref_'):
        referrer_id = int(args[1].replace('ref_', ''))
        if referrer_id != user_id and referrer_id != OWNER_ID and user_id not in referrals_db:
            referrals_db[user_id] = referrer_id
    
    if user_id == OWNER_ID:
        if user_id not in users_db:
            users_db[user_id] = {
                "name": user_name,
                "username": message.from_user.username,
                "joined": time.time(),
                "requests": 0,
                "credits": 999999,
                "referrals": 0
            }
        
        welcome_text = f"""
╔══════════════════════╗
     🚀 𝗪𝗘𝗟𝗖𝗢𝗠𝗘 𝗢𝗪𝗡𝗘𝗥 🚀
╚══════════════════════╝

🔹 𝗨𝗦𝗘𝗥: `{user_name}`
🔹 𝗜𝗗: `{user_id}`
🔹 𝗦𝗧𝗔𝗧𝗨𝗦: 𝗢𝗪𝗡𝗘𝗥
🔹 𝗖𝗥𝗘𝗗𝗜𝗧𝗦: ∞ 𝗨𝗡𝗟𝗜𝗠𝗜𝗧𝗘𝗗

━━━━━━━━━━━━━━━━━━━━━
𝗔𝗩𝗔𝗜𝗟𝗔𝗕𝗟𝗘 𝗖𝗢𝗠𝗠𝗔𝗡𝗗𝗦:
━━━━━━━━━━━━━━━━━━━━━

📱 /num `7556432456`
🏦 /ifsc `SBIN0001234`
🚗 /vehicle `HR26DA1337`
💳 /upi `8235633943@fam`
👤 /tg `1234567890`
🔍 /name `abhiraaj`
📷 /insta `ankit.vaid`
🆔 /aadhar `639966299480`
👨‍👩‍👧 /family `123456789012`
📮 /pin `110001`
🌐 /ip `8.8.8.8`
🚗 /rc `HR26EV0001`
🆔 /pan `AXDPR2606K`
📞 /pk `03001234567`
🐙 /git `octocat`
🎮 /ff `123456789`
🎯 /bgmi `5121439477`

━━━━━━━━━━━━━━━━━━━━━
𝗔𝗗𝗠𝗜𝗡: /admin for panel
"""
        bot.send_message(message.chat.id, welcome_text, parse_mode="Markdown")
        return
    
    if is_user_verified(user_id):
        if user_id not in users_db:
            referred_by = referrals_db.get(user_id)
            credits = NEW_USER_CREDIT
            if referred_by and referred_by in users_db and referred_by != user_id:
                users_db[referred_by]["credits"] += REFER_CREDIT
                users_db[referred_by]["referrals"] += 1
                credits += REFER_CREDIT
            users_db[user_id] = {
                "name": user_name,
                "username": message.from_user.username,
                "joined": time.time(),
                "requests": 0,
                "credits": credits,
                "referrals": 0
            }
        
        welcome_text = f"""
╔══════════════════════╗
     🎉 𝗪𝗘𝗟𝗖𝗢𝗠𝗘 𝗕𝗥𝗢 🎉
╚══════════════════════╝

🔹 𝗨𝗦𝗘𝗥: `{user_name}`
🔹 𝗜𝗗: `{user_id}`
🔹 𝗦𝗧𝗔𝗧𝗨𝗦: 𝗩𝗘𝗥𝗜𝗙𝗜𝗘𝗗 𝗠𝗘𝗠𝗕𝗘𝗥
🔹 𝗖𝗥𝗘𝗗𝗜𝗧𝗦: `{users_db[user_id]['credits']}`

━━━━━━━━━━━━━━━━━━━━━
𝗔𝗩𝗔𝗜𝗟𝗔𝗕𝗟𝗘 𝗖𝗢𝗠𝗠𝗔𝗡𝗗𝗦:
━━━━━━━━━━━━━━━━━━━━━

📱 /num `7556432456`
🏦 /ifsc `SBIN0001234`
🚗 /vehicle `HR26DA1337`
💳 /upi `8235633943@fam`
👤 /tg `1234567890`
🔍 /name `abhiraaj`
📷 /insta `ankit.vaid`
🆔 /aadhar `639966299480`
👨‍👩‍👧 /family `123456789012`
📮 /pin `110001`
🌐 /ip `8.8.8.8`
🚗 /rc `HR26EV0001`
🆔 /pan `AXDPR2606K`
📞 /pk `03001234567`
🐙 /git `octocat`
🎮 /ff `123456789`
🎯 /bgmi `5121439477`
"""
        bot.send_message(message.chat.id, welcome_text, parse_mode="Markdown", reply_markup=welcome_inline_keyboard(user_id))
    else:
        if not CHANNELS:
            verified_users.add(user_id)
            if user_id not in users_db:
                referred_by = referrals_db.get(user_id)
                credits = NEW_USER_CREDIT
                if referred_by and referred_by in users_db and referred_by != user_id:
                    users_db[referred_by]["credits"] += REFER_CREDIT
                    users_db[referred_by]["referrals"] += 1
                    credits += REFER_CREDIT
                users_db[user_id] = {
                    "name": user_name,
                    "username": message.from_user.username,
                    "joined": time.time(),
                    "requests": 0,
                    "credits": credits,
                    "referrals": 0
                }
            
            welcome_text = f"""
╔══════════════════════╗
     🎉 𝗪𝗘𝗟𝗖𝗢𝗠𝗘 𝗕𝗥𝗢 🎉
╚══════════════════════╝

🔹 𝗨𝗦𝗘𝗥: `{user_name}`
🔹 𝗜𝗗: `{user_id}`
🔹 𝗦𝗧𝗔𝗧𝗨𝗦: 𝗩𝗘𝗥𝗜𝗙𝗜𝗘𝗗 𝗠𝗘𝗠𝗕𝗘𝗥
🔹 𝗖𝗥𝗘𝗗𝗜𝗧𝗦: `{users_db[user_id]['credits']}`

━━━━━━━━━━━━━━━━━━━━━
𝗔𝗩𝗔𝗜𝗟𝗔𝗕𝗟𝗘 𝗖𝗢𝗠𝗠𝗔𝗡𝗗𝗦:
━━━━━━━━━━━━━━━━━━━━━

📱 /num `7556432456`
🏦 /ifsc `SBIN0001234`
🚗 /vehicle `HR26DA1337`
💳 /upi `8235633943@fam`
👤 /tg `1234567890`
🔍 /name `abhiraaj`
📷 /insta `ankit.vaid`
🆔 /aadhar `639966299480`
👨‍👩‍👧 /family `123456789012`
📮 /pin `110001`
🌐 /ip `8.8.8.8`
🚗 /rc `HR26EV0001`
🆔 /pan `AXDPR2606K`
📞 /pk `03001234567`
🐙 /git `octocat`
🎮 /ff `123456789`
🎯 /bgmi `5121439477`
"""
            bot.send_message(message.chat.id, welcome_text, parse_mode="Markdown", reply_markup=welcome_inline_keyboard(user_id))
            return
        
        channels_list = "\n".join([f"• {c['name']}" for c in CHANNELS])
        force_text = f"""
╔══════════════════════╗
   🔒 𝗔𝗖𝗖𝗘𝗦𝗦 𝗗𝗘𝗡𝗜𝗘𝗗 🔒
╚══════════════════════╝

🔹 𝗨𝗦𝗘𝗥: `{user_name}`
🔹 𝗜𝗗: `{user_id}`
🔹 𝗦𝗧𝗔𝗧𝗨𝗦: 𝗡𝗢𝗧 𝗩𝗘𝗥𝗜𝗙𝗜𝗘𝗗

━━━━━━━━━━━━━━━━━━━━━
𝗙𝗢𝗟𝗟𝗢𝗪 𝗧𝗛𝗘𝗦𝗘 𝗦𝗧𝗘𝗣𝗦 :
━━━━━━━━━━━━━━━━━━━━━

𝟭️⃣ 𝗝𝗢𝗜𝗡 𝗔𝗟𝗟 𝗖𝗛𝗔𝗡𝗡𝗘𝗟𝗦:
{channels_list}

𝟮️⃣ 𝗖𝗟𝗜𝗖𝗞 "𝗝𝗢𝗜𝗡𝗘𝗗" 𝗕𝗨𝗧𝗧𝗢𝗡
𝟯️⃣ 𝗚𝗘𝗧 𝟱𝟬 𝗙𝗥𝗘𝗘 𝗖𝗥𝗘𝗗𝗜𝗧𝗦!

*ʏᴏᴜ ᴍᴜsᴛ ᴊᴏɪɴ ᴀʟʟ ᴄʜᴀɴɴᴇʟs ᴛᴏ ᴜsᴇ ᴛʜɪs ʙᴏᴛ*
"""
        bot.send_message(message.chat.id, force_text, parse_mode="Markdown", reply_markup=force_join_markdown())

# ========== वेरिफिकेशन फंक्शन ==========
def is_user_verified(user_id):
    if user_id == OWNER_ID:
        return True
    return user_id in verified_users

# ========== एडमिन कमांड ==========
@bot.message_handler(commands=['admin'])
def admin_command(message):
    if not is_allowed_group(message):
        send_group_restriction_message(message)
        return
    
    user_id = message.from_user.id
    if user_id != OWNER_ID:
        bot.reply_to(message, "❌ 𝗧𝗵𝗶𝘀 𝗰𝗼𝗺𝗺𝗮𝗻𝗱 𝗶𝘀 𝗼𝗻𝗹𝘆 𝗳𝗼𝗿 𝗯𝗼𝘁 𝗼𝘄𝗻𝗲𝗿!")
        return
    bot.send_message(message.chat.id, "⚙️ 𝗔𝗱𝗺𝗶𝗻 𝗣𝗮𝗻𝗲𝗹\n\n𝗦𝗲𝗹𝗲𝗰𝘁 𝗮𝗻 𝗼𝗽𝘁𝗶𝗼𝗻:", parse_mode="Markdown", reply_markup=admin_panel_keyboard())

# ========== नया REMOVE CHANNEL कमांड ==========
@bot.message_handler(commands=['remove'])
def remove_channel_command(message):
    user_id = message.from_user.id
    if user_id != OWNER_ID:
        bot.reply_to(message, "❌ Only owner can use this command!")
        return
    
    try:
        parts = message.text.split()
        if len(parts) != 2:
            bot.reply_to(message, "❌ Usage: /remove 1\n\nUse /channels to see channel numbers")
            return
        
        num = int(parts[1].strip())
        if num < 1 or num > len(CHANNELS):
            bot.reply_to(message, f"❌ Invalid number! Please send a number between 1 and {len(CHANNELS)}\n\nUse /channels to see all channels")
            return
        
        removed = CHANNELS.pop(num - 1)
        save_channels(CHANNELS)
        
        bot.reply_to(message, f"✅ **Channel Removed Successfully!**\n\nRemoved: {removed['name']}\n\n**Remaining Channels:** {len(CHANNELS)}/10", parse_mode="Markdown")
    except ValueError:
        bot.reply_to(message, "❌ Please send a valid number! Example: /remove 1")
    except Exception as e:
        bot.reply_to(message, f"❌ Error: {str(e)}")

# ========== नया CHANNELS कमांड (लिस्ट देखने के लिए) ==========
@bot.message_handler(commands=['channels'])
def list_channels_command(message):
    user_id = message.from_user.id
    if user_id != OWNER_ID:
        bot.reply_to(message, "❌ Only owner can use this command!")
        return
    
    if not CHANNELS:
        bot.reply_to(message, "📋 No channels added yet!\n\nUse /add channel_link|name to add channels.")
        return
    
    channel_list = "📋 **Force Join Channels:**\n\n"
    for i, ch in enumerate(CHANNELS, 1):
        channel_list += f"{i}. **{ch['name']}**\n   🔗 {ch['link']}\n   📛 {ch['username']}\n\n"
    channel_list += f"\n**Total:** {len(CHANNELS)}/10 channels\n\nTo remove: /remove <number>"
    
    bot.reply_to(message, channel_list, parse_mode="Markdown")

# ========== ADD CHANNEL कमांड ==========
@bot.message_handler(commands=['add'])
def add_channel_command(message):
    user_id = message.from_user.id
    if user_id != OWNER_ID:
        bot.reply_to(message, "❌ Only owner can use this command!")
        return
    
    if len(CHANNELS) >= 10:
        bot.reply_to(message, "⚠️ Maximum 10 channels allowed!")
        return
    
    try:
        parts = message.text.split(maxsplit=1)
        if len(parts) != 2:
            bot.reply_to(message, "❌ Usage: /add https://t.me/channel|Channel Name\n\nExample:\n/add https://t.me/lynx_api|Lynx APIs")
            return
        
        text = parts[1].strip()
        if '|' not in text:
            bot.reply_to(message, "❌ Invalid format! Use: link|name\n\nExample: /add https://t.me/lynx_api|Lynx APIs")
            return
        
        link, name = text.split('|', 1)
        link = link.strip()
        name = name.strip()
        
        if not link.startswith('https://t.me/'):
            bot.reply_to(message, "❌ Invalid link! Must start with `https://t.me/`", parse_mode="Markdown")
            return
        
        username = link.replace('https://t.me/', '@')
        if '/' in username:
            username = username.split('/')[0]
        
        new_channel = {"link": link, "username": username, "name": name}
        CHANNELS.append(new_channel)
        save_channels(CHANNELS)
        
        bot.reply_to(message, f"✅ **Channel Added Successfully!**\n\n🔹 Name: {name}\n🔹 Link: {link}\n🔹 Username: {username}\n\n**Total Channels:** {len(CHANNELS)}/10\n\nTo remove: /remove <number>", parse_mode="Markdown")
    except Exception as e:
        bot.reply_to(message, f"❌ Error: {str(e)}")

# ========== बैलेंस, रेफर, रिडीम कॉलबैक ==========
@bot.callback_query_handler(func=lambda call: call.data.startswith('balance_'))
def balance_callback(call):
    user_id = int(call.data.split('_')[1])
    if call.from_user.id != user_id:
        bot.answer_callback_query(call.id, "❌ 𝗧𝗵𝗶𝘀 𝗶𝘀 𝗻𝗼𝘁 𝘆𝗼𝘂𝗿 𝗯𝗮𝗹𝗮𝗻𝗰𝗲!")
        return
    if user_id in users_db:
        credits = users_db[user_id]['credits']
        bot.answer_callback_query(call.id, f"💰 𝗬𝗼𝘂𝗿 𝗕𝗮𝗹𝗮𝗻𝗰𝗲: {credits} 𝗰𝗿𝗲𝗱𝗶𝘁𝘀", show_alert=True)
    else:
        bot.answer_callback_query(call.id, "❌ 𝗨𝘀𝗲𝗿 𝗻𝗼𝘁 𝗳𝗼𝘂𝗻𝗱!")

@bot.callback_query_handler(func=lambda call: call.data.startswith('refer_'))
def refer_callback(call):
    user_id = int(call.data.split('_')[1])
    if call.from_user.id != user_id:
        bot.answer_callback_query(call.id, "❌ 𝗧𝗵𝗶𝘀 𝗶𝘀 𝗻𝗼𝘁 𝘆𝗼𝘂𝗿 𝗿𝗲𝗳𝗲𝗿𝗮𝗹!")
        return
    bot_username = bot.get_me().username
    refer_link = f"https://t.me/{bot_username}?start=ref_{user_id}"
    refer_text = f"""
👥 𝗥𝗘𝗙𝗘𝗥 & 𝗘𝗔𝗥𝗡 𝗖𝗥𝗘𝗗𝗜𝗧𝗦

🔹 𝗬𝗢𝗨𝗥 𝗥𝗘𝗙𝗘𝗥𝗔𝗟 𝗟𝗜𝗡𝗞:
`{refer_link}`

🔹 𝗛𝗼𝘄 𝗶𝘁 𝘄𝗼𝗿𝗸𝘀:
• 𝗦𝗵𝗮𝗿𝗲 𝘁𝗵𝗶𝘀 𝗹𝗶𝗻𝗸 𝘄𝗶𝘁𝗵 𝗳𝗿𝗶𝗲𝗻𝗱𝘀
• 𝗪𝗵𝗲𝗻 𝘁𝗵𝗲𝘆 𝗷𝗼𝗶𝗻 𝘆𝗼𝘂 𝗴𝗲𝘁 {REFER_CREDIT} 𝗰𝗿𝗲𝗱𝗶𝘁𝘀
• 𝗬𝗼𝘂𝗿 𝗳𝗿𝗶𝗲𝗻𝗱𝘀 𝗴𝗲𝘁 {NEW_USER_CREDIT} 𝗰𝗿𝗲𝗱𝗶𝘁𝘀

🔹 𝗬𝗢𝗨𝗥 𝗦𝗧𝗔𝗧𝗦:
• 𝗧𝗼𝘁𝗮𝗹 𝗥𝗲𝗳𝗲𝗿𝗮𝗹𝘀: {users_db.get(user_id, {}).get('referrals', 0)}
• 𝗘𝗮𝗿𝗻𝗶𝗻𝗴𝘀: {users_db.get(user_id, {}).get('referrals', 0) * REFER_CREDIT} 𝗰𝗿𝗲𝗱𝗶𝘁𝘀
"""
    keyboard = InlineKeyboardMarkup()
    close_btn = InlineKeyboardButton("🔙 𝗘𝗫𝗜𝗧", callback_data=f"close_{user_id}")
    keyboard.add(close_btn)
    bot.edit_message_text(refer_text, call.message.chat.id, call.message.message_id, parse_mode="Markdown", reply_markup=keyboard)

@bot.callback_query_handler(func=lambda call: call.data.startswith('redeem_'))
def redeem_callback(call):
    user_id = int(call.data.split('_')[1])
    if call.from_user.id != user_id:
        bot.answer_callback_query(call.id, "❌ 𝗡𝗼𝘁 𝗮𝘂𝘁𝗵𝗼𝗿𝗶𝘇𝗲𝗱!")
        return
    msg = bot.send_message(call.message.chat.id, "🎟️ 𝗥𝗘𝗗𝗘𝗘𝗠 𝗖𝗢𝗗𝗘\n\n𝗦𝗲𝗻𝗱 𝗺𝗲 𝘆𝗼𝘂𝗿 𝗰𝗼𝗱𝗲:", parse_mode="Markdown")
    bot.register_next_step_handler(msg, process_redeem_code, user_id)

def process_redeem_code(message, user_id):
    if message.from_user.id != user_id:
        return
    code = message.text.strip().upper()
    
    if code in REDEEM_CODES:
        code_data = REDEEM_CODES[code]
        if code_data["used_by"] is None:
            if user_id in users_db:
                users_db[user_id]['credits'] += code_data["credits"]
                REDEEM_CODES[code]["used_by"] = user_id
                REDEEM_CODES[code]["used_at"] = time.time()
                bot.reply_to(message, f"✅ 𝗖𝗢𝗗𝗘 𝗥𝗘𝗗𝗘𝗘𝗠𝗘𝗗 𝗦𝗨𝗖𝗖𝗘𝗦𝗦𝗙𝗨𝗟𝗟𝗬!\n\n𝗬𝗼𝘂 𝗴𝗼𝘁 {code_data['credits']} 𝗰𝗿𝗲𝗱𝗶𝘁𝘀!\n𝗡𝗲𝘄 𝗕𝗮𝗹𝗮𝗻𝗰𝗲: {users_db[user_id]['credits']}", parse_mode="Markdown")
            else:
                bot.reply_to(message, "❌ 𝗨𝘀𝗲𝗿 𝗻𝗼𝘁 𝗳𝗼𝘂𝗻𝗱!")
        else:
            bot.reply_to(message, f"❌ 𝗖𝗢𝗗𝗘 𝗔𝗟𝗥𝗘𝗔𝗗𝗬 𝗨𝗦𝗘𝗗!", parse_mode="Markdown")
    else:
        bot.reply_to(message, "❌ 𝗜𝗡𝗩𝗔𝗟𝗜𝗗 𝗖𝗢𝗗𝗘!")

@bot.callback_query_handler(func=lambda call: call.data.startswith('close_'))
def close_callback(call):
    user_id = int(call.data.split('_')[1])
    if call.from_user.id != user_id:
        bot.answer_callback_query(call.id, "❌ 𝗡𝗼𝘁 𝗮𝘂𝘁𝗵𝗼𝗿𝗶𝘇𝗲𝗱!")
        return
    user_name = call.from_user.first_name
    welcome_text = f"""
╔══════════════════════╗
     🎉 𝗪𝗘𝗟𝗖𝗢𝗠𝗘 🎉
╚══════════════════════╝

🔹 𝗨𝗦𝗘𝗥: `{user_name}`
🔹 𝗜𝗗: `{user_id}`
🔹 𝗦𝗧𝗔𝗧𝗨𝗦: 𝗩𝗘𝗥𝗜𝗙𝗜𝗘𝗗 𝗠𝗘𝗠𝗕𝗘𝗥
🔹 𝗖𝗥𝗘𝗗𝗜𝗧𝗦: `{users_db.get(user_id, {}).get('credits', 0)}`

━━━━━━━━━━━━━━━━━━━━━
𝗔𝗩𝗔𝗜𝗟𝗔𝗕𝗟𝗘 𝗖𝗢𝗠𝗠𝗔𝗡𝗗𝗦:
━━━━━━━━━━━━━━━━━━━━━

📱 /num `7556432456`
🏦 /ifsc `SBIN0001234`
🚗 /vehicle `HR26DA1337`
💳 /upi `8235633943@fam`
👤 /tg `1234567890`
🔍 /name `abhiraaj`
📷 /insta `ankit.vaid`
🆔 /aadhar `639966299480`
👨‍👩‍👧 /family `123456789012`
📮 /pin `110001`
🌐 /ip `8.8.8.8`
🚗 /rc `HR26EV0001`
🆔 /pan `AXDPR2606K`
📞 /pk `03001234567`
🐙 /git `octocat`
🎮 /ff `123456789`
🎯 /bgmi `5121439477`
"""
    bot.edit_message_text(welcome_text, call.message.chat.id, call.message.message_id, parse_mode="Markdown", reply_markup=welcome_inline_keyboard(user_id))

# ========== एडमिन पैनल कॉलबैक ==========
@bot.callback_query_handler(func=lambda call: call.data.startswith('admin_'))
def admin_callback(call):
    global BOT_LOCKED, CHANNELS
    if call.from_user.id != OWNER_ID:
        bot.answer_callback_query(call.id, "❌ 𝗢𝗻𝗹𝘆 𝗼𝘄𝗻𝗲𝗿 𝗰𝗮𝗻 𝗮𝗰𝗰𝗲𝘀𝘀 𝘁𝗵𝗶𝘀!")
        return
    
    if call.data == "admin_lock":
        BOT_LOCKED = True
        bot.answer_callback_query(call.id, "🔒 Bot has been LOCKED! Only owner can use.")
        bot.edit_message_text("⚙️ 𝗔𝗱𝗺𝗶𝗻 𝗣𝗮𝗻𝗲𝗹\n\n🔒 Bot is now **LOCKED**\n\nSelect an option:", call.message.chat.id, call.message.message_id, parse_mode="Markdown", reply_markup=admin_panel_keyboard())
        return
    elif call.data == "admin_unlock":
        BOT_LOCKED = False
        bot.answer_callback_query(call.id, "🔓 Bot has been UNLOCKED! All users can use now.")
        bot.edit_message_text("⚙️ 𝗔𝗱𝗺𝗶𝗻 𝗣𝗮𝗻𝗲𝗹\n\n🔓 Bot is now **UNLOCKED**\n\nSelect an option:", call.message.chat.id, call.message.message_id, parse_mode="Markdown", reply_markup=admin_panel_keyboard())
        return
    
    # ========== ADD CHANNEL ==========
    elif call.data == "admin_add_channel":
        if len(CHANNELS) >= 10:
            bot.answer_callback_query(call.id, "⚠️ Maximum 10 channels allowed!", show_alert=True)
            return
        msg = bot.send_message(call.message.chat.id, "➕ **Add Force Join Channel**\n\nSend channel details in this format:\n\n`link|name`\n\nExample:\n`https://t.me/lynx_api|Lynx APIs`\n\n⚠️ Make sure bot is admin in the channel!", parse_mode="Markdown")
        bot.register_next_step_handler(msg, process_add_channel)
    
    # ========== LIST CHANNELS ==========
    elif call.data == "admin_list_channels":
        if not CHANNELS:
            list_text = "📋 **Force Join Channels:**\n\nNo channels added yet!\n\nUse 'ADD CHANNEL' to add channels."
        else:
            list_text = "📋 **Force Join Channels:**\n\n"
            for i, ch in enumerate(CHANNELS, 1):
                list_text += f"{i}. **{ch['name']}**\n   🔗 {ch['link']}\n   📛 {ch['username']}\n\n"
            list_text += f"\n**Total:** {len(CHANNELS)}/10 channels"
        bot.edit_message_text(list_text, call.message.chat.id, call.message.message_id, parse_mode="Markdown", reply_markup=admin_panel_keyboard())
    
    # ========== ALL CODES ==========
    elif call.data == "admin_all_codes":
        if not REDEEM_CODES:
            bot.edit_message_text("📜 **No redeem codes generated yet!**\n\nUse 'GEN CODE' to create one.", call.message.chat.id, call.message.message_id, parse_mode="Markdown", reply_markup=admin_panel_keyboard())
            return
        codes_list = "📜 **ALL REDEEM CODES:**\n\n"
        for code, data in list(REDEEM_CODES.items())[-20:]:
            used_status = "✅ USED" if data["used_by"] else "🟢 ACTIVE"
            used_by = f"by `{data['used_by']}`" if data["used_by"] else "Not used"
            codes_list += f"🎟️ `{code}`\n   💰 {data['credits']} credits\n   📊 {used_status}\n   👤 {used_by}\n   📅 {datetime.fromtimestamp(data['created_at']).strftime('%Y-%m-%d %H:%M')}\n\n"
        bot.edit_message_text(codes_list, call.message.chat.id, call.message.message_id, parse_mode="Markdown", reply_markup=admin_panel_keyboard())
    
    # ========== REMOVE CREDITS ==========
    elif call.data == "admin_remove_credit":
        msg = bot.send_message(call.message.chat.id, "➖ **Remove Credits from User**\n\nSend the user's ID:", parse_mode="Markdown")
        bot.register_next_step_handler(msg, process_remove_credit_userid)
    
    # ========== SEARCH USER ==========
    elif call.data == "admin_search_user":
        msg = bot.send_message(call.message.chat.id, "🔍 **Search User**\n\nSend the user's ID or @username:", parse_mode="Markdown")
        bot.register_next_step_handler(msg, process_search_user)
    
    # ========== BLOCK USER ==========
    elif call.data == "admin_block_user":
        msg = bot.send_message(call.message.chat.id, "🚫 **Block User**\n\nSend the user's ID to block:", parse_mode="Markdown")
        bot.register_next_step_handler(msg, process_block_user)
    
    # ========== UNBLOCK USER ==========
    elif call.data == "admin_unblock_user":
        msg = bot.send_message(call.message.chat.id, "🔓 **Unblock User**\n\nSend the user's ID to unblock:", parse_mode="Markdown")
        bot.register_next_step_handler(msg, process_unblock_user)
    
    # ========== STATS ==========
    elif call.data == "admin_stats":
        uptime_seconds = int(time.time() - bot_start_time)
        uptime_str = f"{uptime_seconds // 3600}h {(uptime_seconds % 3600) // 60}m"
        total_credits = sum(user.get('credits', 0) for user in users_db.values())
        total_referrals = sum(user.get('referrals', 0) for user in users_db.values())
        active_codes = sum(1 for c in REDEEM_CODES.values() if c["used_by"] is None)
        stats_text = f"""
📊 **Bot Statistics**

👥 Total Users: `{len(users_db)}`
📨 Total Requests: `{total_requests}`
⏱️ Uptime: `{uptime_str}`
✅ Verified Users: `{len(verified_users)}`
💰 Total Credits: `{total_credits}`
👥 Total Referrals: `{total_referrals}`
🎟️ Active Codes: `{active_codes}`
🚫 Blocked Users: `{len(BLOCKED_USERS)}`
🔒 Bot Status: `{'LOCKED' if BOT_LOCKED else 'UNLOCKED'}`
📢 Force Join Channels: `{len(CHANNELS)}/10`

**Command Usage:**
📱 /num: `{command_stats['num']}`
🏦 /ifsc: `{command_stats['ifsc']}`
🚗 /vehicle: `{command_stats['vehicle']}`
💳 /upi: `{command_stats['upi']}`
👤 /tg: `{command_stats['tg']}`
🔍 /name: `{command_stats['name']}`
📷 /insta: `{command_stats['insta']}`
🆔 /aadhar: `{command_stats['aadhar']}`
👨‍👩‍👧 /family: `{command_stats['family']}`
📮 /pin: `{command_stats['pin']}`
🌐 /ip: `{command_stats['ip']}`
🚗 /rc: `{command_stats['rc']}`
🆔 /pan: `{command_stats['pan']}`
📞 /pk: `{command_stats['pk']}`
🐙 /git: `{command_stats['git']}`
🎮 /ff: `{command_stats['ff']}`
🎯 /bgmi: `{command_stats['bgmi']}`
        """
        bot.edit_message_text(stats_text, call.message.chat.id, call.message.message_id, parse_mode="Markdown", reply_markup=admin_panel_keyboard())
    
    elif call.data == "admin_credits":
        top_users = sorted(users_db.items(), key=lambda x: x[1]['credits'], reverse=True)[:10]
        credit_text = "💰 **Top 10 Richest Users:**\n\n"
        for i, (uid, data) in enumerate(top_users, 1):
            name = data['name']
            credits = data['credits']
            credit_text += f"{i}. {name} - `{credits}` credits\n"
        bot.edit_message_text(credit_text, call.message.chat.id, call.message.message_id, parse_mode="Markdown", reply_markup=admin_panel_keyboard())
    
    elif call.data == "admin_gencode":
        code = ''.join(random.choices(string.ascii_uppercase + string.digits, k=10))
        code = f"NOBITA{code}"
        msg = bot.send_message(call.message.chat.id, f"🎟️ **Generate Redeem Code**\n\nGenerated Code: `{code}`\n\nEnter credits for this code:", parse_mode="Markdown")
        bot.register_next_step_handler(msg, process_gencode, code)
    
    elif call.data == "admin_add_credit":
        msg = bot.send_message(call.message.chat.id, "➕ **Add Credit to User**\n\nSend the user's ID:", parse_mode="Markdown")
        bot.register_next_step_handler(msg, process_add_credit_userid)
    
    elif call.data == "admin_users":
        user_list = "👥 **Recent Users:**\n\n"
        count = 0
        for uid, info in list(users_db.items())[-10:]:
            count += 1
            username = f"@{info['username']}" if info['username'] else "No username"
            verified = "✅" if uid in verified_users else "❌"
            blocked = "🔒" if uid in BLOCKED_USERS else ""
            user_list += f"{count}. {verified} {blocked} {info['name']} ({username})\n"
            user_list += f"ID: `{uid}` | Credits: {info['credits']} | Ref: {info['referrals']}\n\n"
        user_list += f"\n**Total Users:** {len(users_db)}"
        bot.edit_message_text(user_list, call.message.chat.id, call.message.message_id, parse_mode="Markdown", reply_markup=admin_panel_keyboard())
    
    elif call.data == "admin_verified":
        verified_list = "✅ **Verified Users:**\n\n"
        count = 0
        for uid in list(verified_users)[-10:]:
            count += 1
            user_info = users_db.get(uid, {"name": "Unknown", "username": None, "credits": 0})
            username = f"@{user_info['username']}" if user_info['username'] else "No username"
            verified_list += f"{count}. {user_info['name']} ({username})\n"
            verified_list += f"ID: `{uid}` | Credits: {user_info['credits']}\n\n"
        verified_list += f"\n**Total Verified:** {len(verified_users)}"
        bot.edit_message_text(verified_list, call.message.chat.id, call.message.message_id, parse_mode="Markdown", reply_markup=admin_panel_keyboard())
    
    elif call.data == "admin_commands":
        cmd_text = f"""
📈 **Command Statistics:**

📱 /num: `{command_stats['num']}` times
🏦 /ifsc: `{command_stats['ifsc']}` times
🚗 /vehicle: `{command_stats['vehicle']}` times
💳 /upi: `{command_stats['upi']}` times
👤 /tg: `{command_stats['tg']}` times
🔍 /name: `{command_stats['name']}` times
📷 /insta: `{command_stats['insta']}` times
🆔 /aadhar: `{command_stats['aadhar']}` times
👨‍👩‍👧 /family: `{command_stats['family']}` times
📮 /pin: `{command_stats['pin']}` times
🌐 /ip: `{command_stats['ip']}` times
🚗 /rc: `{command_stats['rc']}` times
🆔 /pan: `{command_stats['pan']}` times
📞 /pk: `{command_stats['pk']}` times
🐙 /git: `{command_stats['git']}` times
🎮 /ff: `{command_stats['ff']}` times
🎯 /bgmi: `{command_stats['bgmi']}` times

**Total Commands:** `{total_requests}`
        """
        bot.edit_message_text(cmd_text, call.message.chat.id, call.message.message_id, parse_mode="Markdown", reply_markup=admin_panel_keyboard())
    
    elif call.data == "admin_uptime":
        uptime_seconds = int(time.time() - bot_start_time)
        days = uptime_seconds // 86400
        hours = (uptime_seconds % 86400) // 3600
        minutes = (uptime_seconds % 3600) // 60
        seconds = uptime_seconds % 60
        start_time_str = datetime.fromtimestamp(bot_start_time).strftime("%Y-%m-%d %H:%M:%S")
        uptime_text = f"""
⏱️ **Bot Uptime**

Started: `{start_time_str}`
Running for: `{days}d {hours}h {minutes}m {seconds}s`

Total Uptime: `{uptime_seconds}` seconds
        """
        bot.edit_message_text(uptime_text, call.message.chat.id, call.message.message_id, parse_mode="Markdown", reply_markup=admin_panel_keyboard())
    
    elif call.data == "admin_broadcast":
        bot.edit_message_text("📨 **Broadcast Mode**\n\nSend the message you want to broadcast to all users.", call.message.chat.id, call.message.message_id, parse_mode="Markdown", reply_markup=InlineKeyboardMarkup().add(InlineKeyboardButton("🔙 BACK", callback_data="admin_back")))
        bot.register_next_step_handler(call.message, process_broadcast)
    
    elif call.data == "admin_back":
        bot.edit_message_text("⚙️ **Admin Panel**\n\nSelect an option:", call.message.chat.id, call.message.message_id, parse_mode="Markdown", reply_markup=admin_panel_keyboard())

# ========== CHANNEL ADD FUNCTION ==========
def process_add_channel(message):
    if message.from_user.id != OWNER_ID:
        return
    try:
        parts = message.text.strip().split('|')
        if len(parts) != 2:
            bot.reply_to(message, "❌ Invalid format! Use: `link|name`\n\nExample: `https://t.me/lynx_api|Lynx APIs`", parse_mode="Markdown")
            return
        link, name = parts[0].strip(), parts[1].strip()
        
        if not link.startswith('https://t.me/'):
            bot.reply_to(message, "❌ Invalid link! Must start with `https://t.me/`", parse_mode="Markdown")
            return
        
        username = link.replace('https://t.me/', '@')
        if '/' in username:
            username = username.split('/')[0]
        
        new_channel = {"link": link, "username": username, "name": name}
        CHANNELS.append(new_channel)
        save_channels(CHANNELS)
        
        bot.reply_to(message, f"✅ **Channel Added Successfully!**\n\n🔹 Name: {name}\n🔹 Link: {link}\n🔹 Username: {username}\n\n**Total Channels:** {len(CHANNELS)}/10\n\nTo remove: /remove <number>", parse_mode="Markdown")
    except Exception as e:
        bot.reply_to(message, f"❌ Error: {str(e)}")

# ========== REMOVE CREDITS FUNCTIONS ==========
def process_remove_credit_userid(message):
    if message.from_user.id != OWNER_ID:
        return
    user_id = message.text.strip()
    if not user_id.isdigit():
        bot.reply_to(message, "❌ Invalid User ID! Please send a numeric ID.")
        return
    user_id = int(user_id)
    admin_remove_credit_temp[OWNER_ID] = user_id
    if user_id not in users_db:
        bot.reply_to(message, f"❌ User ID `{user_id}` not found in database!")
        return
    msg = bot.reply_to(message, f"👤 User Found: {users_db[user_id]['name']}\n💰 Current Credits: {users_db[user_id]['credits']}\n\nNow send the credit amount to REMOVE:", parse_mode="Markdown")
    bot.register_next_step_handler(msg, process_remove_credit_amount)

def process_remove_credit_amount(message):
    if message.from_user.id != OWNER_ID:
        return
    target_user_id = admin_remove_credit_temp.get(OWNER_ID)
    if not target_user_id:
        bot.reply_to(message, "❌ Session expired! Please start again.")
        return
    try:
        amount = int(message.text.strip())
        if amount <= 0:
            bot.reply_to(message, "❌ Please enter a positive number!")
            return
        if users_db[target_user_id]['credits'] < amount:
            bot.reply_to(message, f"❌ User only has {users_db[target_user_id]['credits']} credits! Cannot remove {amount}.")
            return
        users_db[target_user_id]['credits'] -= amount
        bot.reply_to(message, f"✅ Credits Removed Successfully!\n\n👤 User: {users_db[target_user_id]['name']}\n➖ Removed: `{amount}` credits\n💰 New Balance: `{users_db[target_user_id]['credits']}` credits", parse_mode="Markdown")
        admin_remove_credit_temp.pop(OWNER_ID, None)
    except ValueError:
        bot.reply_to(message, "❌ Invalid amount! Please send a number.")

# ========== SEARCH USER FUNCTION ==========
def process_search_user(message):
    if message.from_user.id != OWNER_ID:
        return
    search_term = message.text.strip()
    found_user = None
    
    if search_term.isdigit():
        user_id = int(search_term)
        if user_id in users_db:
            found_user = (user_id, users_db[user_id])
    else:
        username = search_term.replace('@', '').lower()
        for uid, data in users_db.items():
            if data.get('username') and data['username'].lower() == username:
                found_user = (uid, data)
                break
    
    if found_user:
        uid, data = found_user
        user_text = f"""
🔍 **User Found!**

👤 Name: `{data['name']}`
🆔 ID: `{uid}`
📛 Username: @{data['username'] if data['username'] else 'None'}
✅ Verified: {'Yes' if uid in verified_users else 'No'}
🚫 Blocked: {'Yes' if uid in BLOCKED_USERS else 'No'}
💰 Credits: `{data['credits']}`
👥 Referrals: `{data['referrals']}`
📨 Requests: `{data['requests']}`
📅 Joined: `{datetime.fromtimestamp(data['joined']).strftime('%Y-%m-%d %H:%M:%S')}`
        """
        bot.reply_to(message, user_text, parse_mode="Markdown")
    else:
        bot.reply_to(message, f"❌ User not found for: `{search_term}`", parse_mode="Markdown")

# ========== BLOCK USER FUNCTIONS ==========
def process_block_user(message):
    if message.from_user.id != OWNER_ID:
        return
    user_id = message.text.strip()
    if not user_id.isdigit():
        bot.reply_to(message, "❌ Invalid User ID! Please send a numeric ID.")
        return
    user_id = int(user_id)
    if user_id == OWNER_ID:
        bot.reply_to(message, "❌ Cannot block the owner!")
        return
    if user_id in BLOCKED_USERS:
        bot.reply_to(message, f"❌ User `{user_id}` is already blocked!", parse_mode="Markdown")
        return
    BLOCKED_USERS.add(user_id)
    bot.reply_to(message, f"✅ User `{user_id}` has been **BLOCKED** from using the bot!", parse_mode="Markdown")

# ========== UNBLOCK USER FUNCTIONS ==========
def process_unblock_user(message):
    if message.from_user.id != OWNER_ID:
        return
    user_id = message.text.strip()
    if not user_id.isdigit():
        bot.reply_to(message, "❌ Invalid User ID! Please send a numeric ID.")
        return
    user_id = int(user_id)
    if user_id not in BLOCKED_USERS:
        bot.reply_to(message, f"❌ User `{user_id}` is not blocked!", parse_mode="Markdown")
        return
    BLOCKED_USERS.remove(user_id)
    bot.reply_to(message, f"✅ User `{user_id}` has been **UNBLOCKED**!", parse_mode="Markdown")

# ========== ADD CREDIT FUNCTIONS ==========
def process_add_credit_userid(message):
    if message.from_user.id != OWNER_ID:
        return
    user_id = message.text.strip()
    if not user_id.isdigit():
        bot.reply_to(message, "❌ Invalid User ID! Please send a numeric ID.")
        return
    user_id = int(user_id)
    admin_add_credit_temp[OWNER_ID] = user_id
    if user_id not in users_db:
        bot.reply_to(message, f"❌ User ID `{user_id}` not found in database!")
        return
    msg = bot.reply_to(message, f"👤 User Found: {users_db[user_id]['name']}\n💰 Current Credits: {users_db[user_id]['credits']}\n\nNow send the credit amount to ADD:", parse_mode="Markdown")
    bot.register_next_step_handler(msg, process_add_credit_amount)

def process_add_credit_amount(message):
    if message.from_user.id != OWNER_ID:
        return
    target_user_id = admin_add_credit_temp.get(OWNER_ID)
    if not target_user_id:
        bot.reply_to(message, "❌ Session expired! Please start again.")
        return
    try:
        amount = int(message.text.strip())
        if amount <= 0:
            bot.reply_to(message, "❌ Please enter a positive number!")
            return
        users_db[target_user_id]['credits'] += amount
        bot.reply_to(message, f"✅ Credits Added Successfully!\n\n👤 User: {users_db[target_user_id]['name']}\n➕ Added: `{amount}` credits\n💰 New Balance: `{users_db[target_user_id]['credits']}` credits", parse_mode="Markdown")
        try:
            bot.send_message(target_user_id, f"🎉 You Received Credits!\n\n➕ {amount} credits have been added to your account.\n💰 New Balance: `{users_db[target_user_id]['credits']}` credits", parse_mode="Markdown")
        except:
            pass
        admin_add_credit_temp.pop(OWNER_ID, None)
    except ValueError:
        bot.reply_to(message, "❌ Invalid amount! Please send a number.")

def process_gencode(message, code):
    if message.from_user.id != OWNER_ID:
        return
    try:
        credits = int(message.text.strip())
        REDEEM_CODES[code] = {
            "credits": credits,
            "used_by": None,
            "created_by": OWNER_ID,
            "created_at": time.time(),
            "used_at": None
        }
        bot.reply_to(message, f"✅ **Redeem Code Generated!**\n\nCode: `{code}`\nCredits: `{credits}`\n\nShare this code with users!\n\n⚠️ Code can be used only ONCE!", parse_mode="Markdown")
    except:
        bot.reply_to(message, "❌ Invalid credits amount!")

def process_broadcast(message):
    if message.from_user.id != OWNER_ID:
        return
    broadcast_msg = message.text
    sent = 0
    failed = 0
    status_msg = bot.reply_to(message, "📨 Broadcasting started...")
    for user_id in users_db.keys():
        if user_id in BLOCKED_USERS:
            continue
        try:
            bot.send_message(user_id, f"📢 **Broadcast Message**\n\n{broadcast_msg}")
            sent += 1
            time.sleep(0.05)
        except:
            failed += 1
    bot.edit_message_text(f"✅ **Broadcast completed!**\n\n**Sent:** {sent}\n**Failed:** {failed}", message.chat.id, status_msg.message_id, parse_mode="Markdown")

# ========== कमांड हैंडलर ==========
def check_verification_and_credits(message, command_func, command_name):
    global BOT_LOCKED
    user_id = message.from_user.id
    
    if not is_allowed_group(message):
        send_group_restriction_message(message)
        return
    
    if user_id in BLOCKED_USERS and user_id != OWNER_ID:
        bot.reply_to(message, "🚫 **You have been BLOCKED from using this bot!**\n\nContact owner for assistance.")
        return
    
    if BOT_LOCKED and user_id != OWNER_ID:
        bot.reply_to(message, "🔒 **Bot is currently LOCKED by owner!**\n\nPlease try again later.")
        return
    
    if user_id == OWNER_ID:
        command_func(message)
        return
    if not is_user_verified(user_id):
        if not CHANNELS:
            verified_users.add(user_id)
            if user_id not in users_db:
                referred_by = referrals_db.get(user_id)
                credits = NEW_USER_CREDIT
                if referred_by and referred_by in users_db and referred_by != user_id:
                    users_db[referred_by]["credits"] += REFER_CREDIT
                    users_db[referred_by]["referrals"] += 1
                    credits += REFER_CREDIT
                users_db[user_id] = {
                    "name": message.from_user.first_name,
                    "username": message.from_user.username,
                    "joined": time.time(),
                    "requests": 0,
                    "credits": credits,
                    "referrals": 0
                }
            command_func(message)
            return
        
        channels_list = "\n".join([f"• {c['name']}" for c in CHANNELS])
        force_text = f"""
╔══════════════════════╗
   🔒 VERIFICATION REQUIRED 🔒
╚══════════════════════╝

🔹 USER ID: `{user_id}`
🔹 STATUS: NOT VERIFIED

━━━━━━━━━━━━━━━━━━━━━
JOIN ALL CHANNELS:
{channels_list}
AND CLICK JOINED BUTTON
━━━━━━━━━━━━━━━━━━━━━
"""
        bot.reply_to(message, force_text, parse_mode="Markdown", reply_markup=force_join_markdown())
        return
    if user_id in users_db:
        if users_db[user_id]['credits'] >= PER_REQUEST_COST:
            users_db[user_id]['credits'] -= PER_REQUEST_COST
            command_func(message)
        else:
            bot.reply_to(message, f"❌ Insufficient Credits!\n\nYou need {PER_REQUEST_COST} credit per request.\nYour Balance: {users_db[user_id]['credits']} credits\n\nGet more credits:\n👥 Refer friends - Get 10 credits each\n🎟️ Redeem code - Use promo codes", parse_mode="Markdown")
    else:
        bot.reply_to(message, "❌ User not found in database!")

# ========== TG COMMAND (JSON RESPONSE) ==========
@bot.message_handler(commands=['tg'])
def handle_tg_command(message):
    def execute(message):
        global total_requests
        command_stats["tg"] += 1
        total_requests += 1
        if message.from_user.id in users_db:
            users_db[message.from_user.id]["requests"] += 1
        try:
            parts = message.text.split()
            if len(parts) != 2:
                bot.reply_to(message, "❌ Usage: /tg 1234567890")
                return
            user_id_input = parts[1].strip()
            if not user_id_input.isdigit():
                bot.reply_to(message, "❌ Invalid input! Use numeric UserID only")
                return
            processing = bot.reply_to(message, get_animation_message())
            url = APIS["tg"].format(user_id_input)
            response = requests.get(url, timeout=15)
            if response.status_code == 200:
                data = response.json()
                if data.get("success") and "result" in data:
                    result = data["result"]
                    if result.get("success"):
                        formatted = json.dumps(result, indent=2, ensure_ascii=False)
                        bot.edit_message_text(
                            f"👤 **Telegram User Info:**\n```json\n{formatted}\n```",
                            message.chat.id,
                            processing.message_id,
                            parse_mode="Markdown"
                        )
                    else:
                        error_msg = result.get("msg", "No information found")
                        bot.edit_message_text(f"❌ {error_msg}", message.chat.id, processing.message_id)
                else:
                    bot.edit_message_text("NO FOUND INFO", message.chat.id, processing.message_id)
            else:
                bot.edit_message_text("NO FOUND INFO", message.chat.id, processing.message_id)
        except:
            bot.edit_message_text("NO FOUND INFO", message.chat.id, processing.message_id)
    check_verification_and_credits(message, execute, "tg")

# ========== ALL OTHER COMMANDS (JSON RESPONSE) ==========
@bot.message_handler(commands=['num', 'ifsc', 'vehicle', 'upi', 'name', 'insta', 'aadhar', 'family', 'pin', 'ip', 'rc', 'pan', 'pk', 'git', 'ff', 'bgmi'])
def handle_commands(message):
    cmd = message.text.split()[0][1:]
    def execute(message):
        global total_requests
        command_stats[cmd] += 1
        total_requests += 1
        if message.from_user.id in users_db:
            users_db[message.from_user.id]["requests"] += 1
        try:
            parts = message.text.split()
            if len(parts) != 2:
                bot.reply_to(message, f"❌ Usage: /{cmd} value")
                return
            value = parts[1].strip()
            processing = bot.reply_to(message, get_animation_message())
            url = APIS[cmd].format(value)
            response = requests.get(url, timeout=15)
            if response.status_code == 200:
                data = response.json()
                formatted = json.dumps(data, indent=2, ensure_ascii=False)
                
                if len(formatted) > 4000 and cmd in ["name", "family"]:
                    file_data = io.BytesIO(formatted.encode('utf-8'))
                    file_data.name = f"{cmd}_{value}.json"
                    bot.send_document(message.chat.id, file_data, caption=f"📄 **{cmd.upper()} Info**")
                    bot.delete_message(message.chat.id, processing.message_id)
                else:
                    emoji = {"num":"📱", "ifsc":"🏦", "vehicle":"🚗", "upi":"💳", "name":"🔍", "insta":"📷", "aadhar":"🆔", "family":"👨‍👩‍👧", "pin":"📮", "ip":"🌐", "rc":"🚗", "pan":"🆔", "pk":"📞", "git":"🐙", "ff":"🎮", "bgmi":"🎯"}
                    bot.edit_message_text(f"{emoji.get(cmd, '📄')} **{cmd.upper()} Info:**\n```json\n{formatted}\n```", message.chat.id, processing.message_id, parse_mode="Markdown")
            else:
                bot.edit_message_text("NO FOUND INFO", message.chat.id, processing.message_id)
        except:
            bot.edit_message_text("NO FOUND INFO", message.chat.id, processing.message_id)
    check_verification_and_credits(message, execute, cmd)

@bot.message_handler(commands=['help'])
def send_help(message):
    if not is_user_verified(message.from_user.id) and message.from_user.id != OWNER_ID:
        return
    help_text = """
📌 **Available Commands (18 Total):**

📱 /num `7556432456` - Phone info
🏦 /ifsc `SBIN0001234` - Bank info
🚗 /vehicle `HR26DA1337` - Vehicle info
💳 /upi `8235633943@fam` - UPI info
👤 /tg `1234567890` - Telegram user info
🔍 /name `abhiraaj` - Name info (File)
📷 /insta `ankit.vaid` - Instagram info
🆔 /aadhar `639966299480` - Aadhaar info
👨‍👩‍👧 /family `123456789012` - Family info (File)
📮 /pin `110001` - Pincode info
🌐 /ip `8.8.8.8` - IP info
🚗 /rc `HR26EV0001` - RC info
🆔 /pan `AXDPR2606K` - PAN info
📞 /pk `03001234567` - Pakistan number
🐙 /git `octocat` - GitHub info
🎮 /ff `123456789` - Free Fire info
🎯 /bgmi `5121439477` - BGMI info

💰 **Credits System:**
• Each command costs 1 credit
• Get 50 credits on joining
• Refer friends to earn 10 credits each
• Use redeem codes for bonus credits
"""
    bot.reply_to(message, help_text, parse_mode="Markdown")

# ========== BOT START ==========
if __name__ == "__main__":
    print("="*60)
    print("🚀 NOBITA OSINT BOT - FINAL VERSION")
    print("="*60)
    print(f"🤖 Bot Token: {BOT_TOKEN[:10]}...")
    print(f"👑 Owner ID: {OWNER_ID}")
    print(f"📍 Allowed Group: {ALLOWED_GROUP}")
    print("\n📢 FORCE JOIN CHANNELS:")
    if CHANNELS:
        for ch in CHANNELS:
            print(f"   • {ch['name']}: {ch['link']}")
    else:
        print("   • No channels added yet.")
    print("\n✅ COMMANDS:")
    print("✓ /add link|name - Add channel")
    print("✓ /remove <number> - Remove channel")
    print("✓ /channels - List all channels")
    print("✓ /admin - Admin panel")
    print("✓ 18 OSINT commands")
    print("="*60)
    print("Bot is running... Press Ctrl+C to stop")
    print("="*60)
    
    try:
        bot.infinity_polling()
    except KeyboardInterrupt:
        print("\n👋 Bot stopped by user")
    except Exception as e:
        print(f"❌ Error: {e}")