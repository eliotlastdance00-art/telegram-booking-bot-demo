import unittest
from unittest.mock import AsyncMock, MagicMock
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

class TestBotStartConfig(unittest.TestCase):
    def test_config_import(self):
        import config
        self.assertTrue(hasattr(config, "BOT_TOKEN"))
        self.assertTrue(hasattr(config, "OWNER_CHAT_ID"))

    def test_bot_import(self):
        import bot
        self.assertTrue(hasattr(bot, "start"))
        self.assertTrue(hasattr(bot, "main"))
        self.assertTrue(hasattr(bot, "SELECTING_ACTION"))
        self.assertTrue(hasattr(bot, "FAQ_CHOICE"))
        self.assertTrue(hasattr(bot, "BOOKING_NAME"))
        self.assertTrue(hasattr(bot, "BOOKING_SERVICE"))
        self.assertTrue(hasattr(bot, "BOOKING_DATETIME"))
        self.assertTrue(hasattr(bot, "BOOKING_CONFIRM"))

    def test_bot_handlers_exist(self):
        import bot
        self.assertTrue(callable(bot.start))
        self.assertTrue(callable(bot.menu_callback))
        self.assertTrue(callable(bot.faq_callback))
        self.assertTrue(callable(bot.booking_name))
        self.assertTrue(callable(bot.booking_service_callback))
        self.assertTrue(callable(bot.booking_datetime))
        self.assertTrue(callable(bot.booking_confirm_callback))
        self.assertTrue(callable(bot.cancel))
        self.assertTrue(callable(bot.fallback_text))

class TestBotNonTextInput(unittest.IsolatedAsyncioTestCase):
    async def test_booking_name_non_text(self):
        import bot
        update = MagicMock()
        update.message = MagicMock()
        update.message.text = None
        update.message.reply_text = AsyncMock()
        context = MagicMock()

        result = await bot.booking_name(update, context)
        self.assertEqual(result, bot.BOOKING_NAME)
        update.message.reply_text.assert_awaited_with("Please send text")

    async def test_booking_datetime_non_text(self):
        import bot
        update = MagicMock()
        update.message = MagicMock()
        update.message.text = None
        update.message.reply_text = AsyncMock()
        context = MagicMock()

        result = await bot.booking_datetime(update, context)
        self.assertEqual(result, bot.BOOKING_DATETIME)
        update.message.reply_text.assert_awaited_with("Please send text")

    async def test_fallback_text_non_text(self):
        import bot
        update = MagicMock()
        update.message = MagicMock()
        update.message.text = None
        update.message.reply_text = AsyncMock()
        context = MagicMock()

        result = await bot.fallback_text(update, context)
        self.assertEqual(result, bot.SELECTING_ACTION)
        update.message.reply_text.assert_awaited_with("Please send text")

class TestHtmlEscaping(unittest.IsolatedAsyncioTestCase):
    async def test_booking_name_escapes_user_input(self):
        import bot
        update = MagicMock()
        update.message = MagicMock()
        update.message.text = "<b>Ann_*</b>"
        update.message.reply_text = AsyncMock()
        context = MagicMock()
        context.user_data = {}

        result = await bot.booking_name(update, context)
        self.assertEqual(result, bot.BOOKING_SERVICE)
        sent = update.message.reply_text.await_args.args[0]
        self.assertIn("&lt;b&gt;Ann_*&lt;/b&gt;", sent)
        self.assertNotIn("<b>Ann", sent)


if __name__ == "__main__":
    unittest.main()
