# 🤖 Trade Notifier Telegram Bot

Бот для мониторинга приватных Telegram каналов и рассылки сообщений подписчикам.

## 📋 Возможности

- Мониторинг нескольких приватных Telegram каналов одновременно
- Автоматическая рассылка сообщений подписчикам бота
- Поддержка текстовых сообщений и медиаконтента
- Логирование всех операций
- Кроссплатформенная поддержка (Linux, Windows)

## 📦 Требования

- Python 3.8+
- Telegram Account с активным аккаунтом
- Доступ к приватным каналам, которые будут мониторится

## 🚀 Установка

### Linux

```bash
# Дать разрешение на выполнение скрипта
chmod +x setup_linux.sh

# Запустить скрипт установки
./setup_linux.sh

# Активировать виртуальное окружение
source venv_linux/bin/activate
```

### Windows

```bash
# Запустить скрипт установки
setup_windows.bat

# Скрипт автоматически активирует виртуальное окружение
```

## 🔧 Конфигурация

### 1. Получить Telegram API credentials

1. Перейти на https://my.telegram.org/apps
2. Войти с помощью номера телефона
3. Создать новое приложение
4. Скопировать `API_ID` и `API_HASH`

### 2. Получить Bot Token

1. Написать @BotFather в Telegram
2. Создать нового бота командой `/newbot`
3. Скопировать полученный Token

### 3. Найти ID приватных каналов

Способ 1 - Через Telegram Web:

```
URL: https://web.telegram.org/k/#@channel_name
ID = -100XXXXXXXXXXX
```

Способ 2 - Программно:

```python
# После авторизации можно получить список диалогов
from telethon.sync import TelegramClient
client = TelegramClient('session', api_id, api_hash)
client.start()
async for dialog in client.get_dialogs():
    print(f"{dialog.name}: {dialog.id}")
```

### 4. Создать .env файл

Скопировать `.env.example` в `.env`:

```bash
cp .env.example .env
```

Отредактировать `.env` с вашими данными:

```env
# Telegram API credentials
API_ID=123456789
API_HASH=your_api_hash_here
PHONE=+79991234567
BOT_TOKEN=123456789:ABCDEFGHijklmnopqrstuvwxyz

# Channels to monitor (comma-separated IDs)
CHANNELS_TO_MONITOR=-1001234567890,-1001234567891
```

## ▶️ Запуск

### Linux/Mac

```bash
# Активировать окружение (если еще не активировано)
source venv_linux/bin/activate

# Запустить бота
python -m src.main
```

### Windows

```batch
# Активировать окружение (если еще не активировано)
venv_windows\Scripts\activate.bat

# Запустить бота
python -m src.main
```

## 📁 Структура проекта

```
tradeNotifier/
├── src/                      # Исходный код бота
│   ├── __init__.py
│   ├── main.py              # Точка входа
│   ├── bot.py               # Основная логика бота
│   ├── config.py            # Конфигурация
│   └── handlers.py          # (Будущее: обработчики команд)
├── venv_linux/              # Виртуальное окружение для Linux
├── venv_windows/            # Виртуальное окружение для Windows
├── requirements.txt         # Зависимости Python
├── .env.example             # Пример конфигурации
├── .env                     # Конфигурация (НЕ добавлять в git!)
├── setup_linux.sh           # Скрипт установки для Linux
├── setup_windows.bat        # Скрипт установки для Windows
├── README.md                # Этот файл
└── .gitignore              # (Рекомендуется создать)
```

## 🏗️ Архитектура

```
┌─────────────────────────────────────────────┐
│       Telegram Private Channels               │
│     (Monitoring via User Account)            │
└──────────────────┬──────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────┐
│   TradeNotifierBot (User Client)             │
│  - Listens to private channels               │
│  - Receives new messages                     │
│  - Triggers forwarding                       │
└──────────────────┬──────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────┐
│   Message Handler                            │
│  - Filters messages                          │
│  - Formats content                           │
│  - Prepares for distribution                 │
└──────────────────┬──────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────┐
│   Telegram Bot API                           │
│  - Forwards to Bot Token                     │
│  - Sends to subscribers                      │
└──────────────────┬──────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────┐
│     Bot Subscribers                          │
│  (Users subscribed to the bot)               │
└─────────────────────────────────────────────┘
```

## 🔐 Безопасность

⚠️ **ВАЖНО:**

1. **Никогда не коммитьте .env файл!** Добавьте его в `.gitignore`
2. Храните API credentials в безопасности
3. Не делитесь Bot Token с кем-либо
4. Используйте отдельный аккаунт для бота если возможно

### Рекомендуемый .gitignore

```
.env
.env.local
venv_linux/
venv_windows/
__pycache__/
*.pyc
*.pyo
*.egg-info/
.DS_Store
*.session
*.session-journal
```

## 🐛 Troubleshooting

### Ошибка: "Connection failed"

- Проверьте интернет соединение
- Убедитесь, что Telegram API не заблокирован в вашей стране
- Попробуйте использовать VPN если нужно

### Ошибка: "Invalid API credentials"

- Перепроверьте API_ID и API_HASH на https://my.telegram.org/apps
- Убедитесь, что они правильно скопированы в .env

### Ошибка: "Phone number invalid"

- Используйте номер телефона с кодом страны (+79991234567)
- Убедитесь, что аккаунт активен в Telegram

### Бот не получает сообщения

- Проверьте, что вы подписаны на каналы в CHANNELS_TO_MONITOR
- Убедитесь, что канальы приватные и вы имеете доступ
- Проверьте логи для ошибок

## 📚 Дополнительные ресурсы

- [Telethon Документация](https://docs.telethon.dev/)
- [Telegram Bot API](https://core.telegram.org/bots/api)
- [Telegram API Credentials](https://my.telegram.org/apps)

## 📝 Лицензия

MIT License

## 💬 Поддержка

Если возникли проблемы или вопросы, проверьте логи бота для дополнительной информации.

---

**Версия:** 1.0.0  
**Последнее обновление:** 2025-12-10
# notifyTeleram
