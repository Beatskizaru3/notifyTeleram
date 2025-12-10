from telethon import TelegramClient, events
import logging
from .config import API_ID, API_HASH, PHONE, BOT_TOKEN, CHANNELS_TO_MONITOR, SESSION_NAME

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class TradeNotifierBot:
    def __init__(self):
        self.user_client = TelegramClient(f'{SESSION_NAME}_user', API_ID, API_HASH)
        self.bot_token = BOT_TOKEN
        self.channels_to_monitor = CHANNELS_TO_MONITOR
        self.subscribers = set()
        
    async def start_user_client(self):
        """Start user client to listen to private channels"""
        try:
            await self.user_client.start(phone=PHONE)
            logger.info("✓ User client started successfully")
        except Exception as e:
            logger.error(f"✗ Error starting user client: {e}")
            raise
        
    async def setup_message_listener(self):
        """Setup listener for messages from monitored channels"""
        @self.user_client.on(events.NewMessage(chats=self.channels_to_monitor))
        async def handle_new_message(event):
            try:
                message = event.message
                chat = await event.get_chat()
                
                # Log message
                message_preview = message.text[:100] if message.text else "[Media message]"
                logger.info(f"📨 New message from {chat.title}: {message_preview}...")
                
                # Format message with channel name and divider
                formatted_message = self.format_message(chat.title, message)
                
                # Forward to subscribers
                await self.forward_to_subscribers(chat.title, formatted_message)
                
            except Exception as e:
                logger.error(f"✗ Error handling message: {e}")
        
        logger.info(f"✓ Message listener setup for {len(self.channels_to_monitor)} channels")
        
    def format_message(self, channel_name, message):
        """Format message with channel name and divider"""
        divider = "━" * 50
        
        message_text = message.text if message.text else "[Media message]"
        
        formatted = f"""📢 {channel_name}
{divider}
{message_text}"""
        return formatted
        
    async def forward_to_subscribers(self, channel_name, formatted_message):
        """Forward message to all subscribers"""
        try:
            # TODO: Implement subscriber management and message forwarding
            if self.subscribers:
                logger.info(f"📤 Forwarding message from '{channel_name}' to {len(self.subscribers)} subscribers")
            else:
                logger.debug(f"No subscribers to forward message from '{channel_name}'")
        except Exception as e:
            logger.error(f"✗ Error forwarding message: {e}")
        
    async def run(self):
        """Run the bot"""
        try:
            logger.info("🚀 Starting Trade Notifier Bot...")
            await self.start_user_client()
            await self.setup_message_listener()
            logger.info("✓ Bot is running and listening for messages...")
            await self.user_client.run_until_disconnected()
        except KeyboardInterrupt:
            logger.info("⏹️  Bot stopped by user")
        except Exception as e:
            logger.error(f"✗ Bot error: {e}")
            raise
        finally:
            await self.user_client.disconnect()
            logger.info("✓ Disconnected from Telegram")
