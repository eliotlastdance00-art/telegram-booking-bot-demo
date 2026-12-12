<p align="center">
  <img src="docs/logo.svg" alt="Booking bot logo" width="112" />
</p>

<h1 align="center">Telegram Booking & FAQ Bot</h1>

<p align="center">
  <b>Your customers book an appointment in Telegram. You get every booking on your phone, instantly.</b><br/>
  For salons, barbers, clinics, studios, tutors and any business that takes appointments.
</p>

<p align="center">
  <a href="https://github.com/eliotlastdance00-art/telegram-booking-bot-demo/actions/workflows/tests.yml"><img src="https://github.com/eliotlastdance00-art/telegram-booking-bot-demo/actions/workflows/tests.yml/badge.svg" alt="tests" /></a>
  <img src="https://img.shields.io/badge/python-3.10%20%7C%203.12%20%7C%203.13-3776AB?logo=python&logoColor=white" alt="Python 3.10 | 3.12 | 3.13" />
  <img src="https://img.shields.io/badge/python--telegram--bot-v22-26A5E4?logo=telegram&logoColor=white" alt="python-telegram-bot v22" />
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-green" alt="MIT license" /></a>
</p>

<p align="center">
  <a href="#-features">Features</a> •
  <a href="#-how-it-works">How it works</a> •
  <a href="#-quick-start">Quick start</a> •
  <a href="#-customise-it">Customise</a> •
  <a href="#-want-one-for-your-business">Hire me</a>
</p>

<p align="center">
  <img src="docs/screenshot.jpg" alt="Booking bot: the customer books in a few taps and the owner gets the request instantly" width="860" />
</p>

> [!NOTE]
> **Demo project.** The business name, address and prices inside the bot are placeholders, not a real client. The screenshot is taken from the running bot.

## ✨ Features

| | Feature | What it does |
|---|---|---|
| 📋 | **Main menu** | `/start` opens inline buttons: FAQs, book an appointment, contact |
| ❓ | **FAQ answers** | Opening hours, prices and location, one tap each |
| 🗓 | **Step-by-step booking** | Name → service → date and time → summary → confirm |
| 🔔 | **Owner notification** | Every confirmed booking is forwarded to the owner's Telegram |
| ↩️ | **Cancel anytime** | `/cancel` works at every step of the conversation |
| 🛡 | **Safe input** | User text is HTML-escaped; stickers and photos get a polite "please send text" |
| 🔑 | **No secrets in code** | Bot token and owner ID come from environment variables |

## 🧭 How it works

```mermaid
flowchart LR
    A([Customer: /start]) --> B{Menu}
    B -->|FAQ| C[Hours · Prices · Location]
    B -->|Book| D[Name] --> E[Service] --> F[Date & time] --> G[Summary]
    G -->|Confirm| H([✅ Booking confirmed])
    G -->|Cancel| B
    H -. instant message .-> O[(📱 Owner's Telegram)]
```

The conversation is a `ConversationHandler` state machine, so each step validates its own input and the customer can never get stuck between steps.

## 🚀 Quick start

```bash
git clone https://github.com/eliotlastdance00-art/telegram-booking-bot-demo.git
cd telegram-booking-bot-demo
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env              # then put your values in .env
python bot.py
```

| Variable | Where to get it |
|---|---|
| `TELEGRAM_BOT_TOKEN` | [@BotFather](https://t.me/BotFather) → `/newbot` |
| `OWNER_CHAT_ID` | [@userinfobot](https://t.me/userinfobot) → your numeric ID |

## 🧪 Tests

```bash
python -m unittest discover -s tests -v
```

The tests cover handler registration, non-text input at each step, and HTML escaping of user input. They run on every push in GitHub Actions on Python 3.10, 3.12 and 3.13.

## 🎨 Customise it

Edit the texts and prices in `bot.py` (`faq_callback`, `menu_callback`, `booking_name`). Popular extras:

- 📊 Save every booking to **Google Sheets** (see the [lead bot demo](https://github.com/eliotlastdance00-art/telegram-sheets-lead-bot-demo))
- 🌍 Several languages (for example English, Russian, Turkish)
- 🕘 Available time slots and reminders before the appointment
- 👤 Admin commands for the owner
- ☁️ Hosting on a server so the bot runs 24/7

## 📁 Project structure

```
bot.py            conversation handlers and menus
config.py         reads settings from environment variables
tests/            unit tests (unittest)
docs/             logo and screenshot
.env.example      template for your settings
```

## 🤖 More demos

| Demo | What it shows |
|---|---|
| [Cafe order bot](https://github.com/eliotlastdance00-art/telegram-cafe-order-bot-demo) | Menu, cart, delivery or pickup, order sent to the owner |
| [Lead bot + Google Sheets](https://github.com/eliotlastdance00-art/telegram-sheets-lead-bot-demo) | Lead form that saves every submission to a Google Sheet |

## 💼 Want one for your business?

I build custom Telegram bots for small businesses: bookings, orders, lead forms, Google Sheets, admin notifications and hosting. You get the full source code and a setup guide.

<a href="https://www.fiverr.com/s/zAzbLoe"><img src="https://img.shields.io/badge/Order%20on%20Fiverr-1DBF73?style=for-the-badge&logo=fiverr&logoColor=white" alt="Order on Fiverr" /></a>

---

<sub>Built with <a href="https://python-telegram-bot.org/">python-telegram-bot</a> v22 · MIT license · by <a href="https://github.com/eliotlastdance00-art">Osman</a></sub>
