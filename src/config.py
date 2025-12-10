import os
from dotenv import load_dotenv

load_dotenv()

# Telegram API credentials
API_ID = int(os.getenv('API_ID', 0))
API_HASH = os.getenv('API_HASH', '')
PHONE = os.getenv('PHONE', '')
BOT_TOKEN = os.getenv('BOT_TOKEN', '')

# Channels to monitor
CHANNELS_TO_MONITOR = os.getenv('CHANNELS_TO_MONITOR', '').split(',')
CHANNELS_TO_MONITOR = [int(ch.strip()) for ch in CHANNELS_TO_MONITOR if ch.strip()]

# Session file
SESSION_NAME = 'trade_notifier_session'
