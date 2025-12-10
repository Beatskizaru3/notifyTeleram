import asyncio
from telethon import TelegramClient
from src.config import API_ID, API_HASH, PHONE, SESSION_NAME

CHANNEL_NAMES = [
    "PROFITLOCK X NOA",
    "ANON x NOA Official",
    "FUZION x NOA Official",
    "AXIS x NOA Official",
    "HARMONEY x NOA Official"
]

async def find_channels():
    client = TelegramClient(SESSION_NAME, API_ID, API_HASH)
    await client.start(phone=PHONE)
    
    print("🔍 Поиск каналов...\n")
    found_channels = []
    
    try:
        # Ищем каналы в диалогах
        async for dialog in client.iter_dialogs():
            if dialog.is_channel:
                for channel_name in CHANNEL_NAMES:
                    if channel_name.lower() in dialog.title.lower():
                        print(f"✅ Найден канал: {dialog.title}")
                        print(f"   ID: {dialog.id}")
                        print(f"   Entity ID: {dialog.entity.id}")
                        print("-" * 50)
                        found_channels.append({
                            'name': dialog.title,
                            'id': dialog.id
                        })
        
        if found_channels:
            print(f"\n📋 Найдено каналов: {len(found_channels)}")
            print("\n🔗 Для .env используйте:")
            ids = ','.join([str(ch['id']) for ch in found_channels])
            print(f"CHANNELS_TO_MONITOR={ids}")
        else:
            print("❌ Каналы не найдены. Проверьте:")
            print("1. Вы подписаны на эти каналы?")
            print("2. Правильно ли написаны названия?")
            print("\n📝 Все ваши каналы:")
            async for dialog in client.iter_dialogs():
                if dialog.is_channel:
                    print(f"  - {dialog.title} (ID: {dialog.id})")
    
    finally:
        await client.disconnect()

if __name__ == '__main__':
    asyncio.run(find_channels())
