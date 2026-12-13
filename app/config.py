import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN", "").strip()

ADMIN_IDS = [
    int(admin_id.strip())
    for admin_id in os.getenv("ADMIN_IDS", "").split(",")
    if admin_id.strip().isdigit()
]

if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN topilmadi!")

if not ADMIN_IDS:
    print("DIQQAT: Admin ID lar kiritilmagan!")
else:
    print(f"Adminlar yuklandi: {ADMIN_IDS}")