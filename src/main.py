import asyncio
import logging
from .bot import TradeNotifierBot

logger = logging.getLogger(__name__)


async def main():
    """Main entry point"""
    try:
        bot = TradeNotifierBot()
        await bot.run()
    except Exception as e:
        logger.error(f"Fatal error: {e}")
        exit(1)


if __name__ == '__main__':
    asyncio.run(main())
