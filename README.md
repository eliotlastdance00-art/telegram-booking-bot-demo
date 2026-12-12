# Telegram Booking & FAQ Bot (Demo)

> **Demo project** by BotForge Studio. The business, address and prices inside the bot are placeholders, not a real client.

A small-business Telegram bot that answers common questions, shows services and prices, takes bookings step by step, and forwards each confirmed booking to the owner's Telegram.

## Features

- `/start` menu with inline buttons: FAQs, booking, contact
- FAQ answers: opening hours, prices, location
- Booking flow: name → service → date/time → summary → confirm
- Instant owner notification for every confirmed booking
- Safe input handling: user text is HTML-escaped; stickers/photos get a polite "Please send text"
- `/cancel` at any step
- Token and owner ID come from environment variables, never from code

## Quick start

```bash
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env              # then put your values in .env
python bot.py
```

| Variable | Where to get it |
|---|---|
| `TELEGRAM_BOT_TOKEN` | [@BotFather](https://t.me/BotFather) → `/newbot` |
| `OWNER_CHAT_ID` | [@userinfobot](https://t.me/userinfobot) |

## Tests

```bash
python -m unittest discover -s tests -v
```

## Customising for your business

Edit the texts and prices in `bot.py` (`faq_callback`, `menu_callback`, `booking_name`). Typical extras: Google Sheets logging, multiple languages, admin commands, payments.

## Need one for your business?

BotForge Studio builds custom Telegram bots for cafes, shops, salons and service businesses. Built with [python-telegram-bot](https://python-telegram-bot.org/) v22.

## License

MIT
