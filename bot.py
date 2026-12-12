import html
import logging
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.constants import ParseMode
from telegram.ext import (
    Application,
    CallbackQueryHandler,
    CommandHandler,
    ContextTypes,
    ConversationHandler,
    MessageHandler,
    filters,
)
from config import BOT_TOKEN, OWNER_CHAT_ID

# Enable logging
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)
logger = logging.getLogger(__name__)

TEXT_ONLY_MSG = "Please send text"

# Conversation states for booking flow
(
    SELECTING_ACTION,
    FAQ_CHOICE,
    BOOKING_NAME,
    BOOKING_SERVICE,
    BOOKING_DATETIME,
    BOOKING_CONFIRM,
) = range(6)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Send welcome message and main menu on /start."""
    user = update.effective_user
    logger.info("User %s started the bot.", user.first_name)

    keyboard = [
        [InlineKeyboardButton("❓ FAQs & Info", callback_data="menu_faq")],
        [InlineKeyboardButton("📅 Book Appointment / Service", callback_data="menu_book")],
        [InlineKeyboardButton("📞 Contact & Location", callback_data="menu_contact")],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    welcome_text = (
        f"Hello {html.escape(user.first_name or 'there')}! Welcome to <b>BotForge Cafe &amp; Services Demo</b>.\n\n"
        "I am your automated AI assistant. How can I help you today? Please choose an option below:"
    )

    if update.message:
        await update.message.reply_text(welcome_text, reply_markup=reply_markup, parse_mode=ParseMode.HTML)
    elif update.callback_query:
        query = update.callback_query
        await query.answer()
        await query.edit_message_text(welcome_text, reply_markup=reply_markup, parse_mode=ParseMode.HTML)

    return SELECTING_ACTION


async def menu_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Handle main menu button selections."""
    query = update.callback_query
    await query.answer()
    data = query.data

    if data == "menu_faq":
        keyboard = [
            [InlineKeyboardButton("🕒 Business Hours", callback_data="faq_hours")],
            [InlineKeyboardButton("💰 Pricing & Services", callback_data="faq_pricing")],
            [InlineKeyboardButton("📍 Location & Parking", callback_data="faq_location")],
            [InlineKeyboardButton("« Back to Main Menu", callback_data="menu_main")],
        ]
        await query.edit_message_text(
            "Please select a question below:", reply_markup=InlineKeyboardMarkup(keyboard)
        )
        return FAQ_CHOICE

    elif data == "menu_book":
        await query.edit_message_text(
            "Let's book your appointment!\n\nPlease enter your <b>Full Name</b>:",
            parse_mode=ParseMode.HTML,
        )
        return BOOKING_NAME

    elif data == "menu_contact":
        keyboard = [[InlineKeyboardButton("« Back to Main Menu", callback_data="menu_main")]]
        contact_text = (
            "📞 <b>Contact &amp; Location Info</b>\n\n"
            "• Address: 123 Innovation Street, Tech City\n"
            "• Phone: +1 (555) 019-2834\n"
            "• Email: support@botforgestudio.mock\n"
            "• Hours: Mon-Sat 9:00 AM - 8:00 PM"
        )
        await query.edit_message_text(
            contact_text, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode=ParseMode.HTML
        )
        return SELECTING_ACTION

    elif data == "menu_main":
        return await start(update, context)

    return SELECTING_ACTION


async def faq_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Handle FAQ topic selections."""
    query = update.callback_query
    await query.answer()
    data = query.data

    keyboard = [
        [InlineKeyboardButton("🕒 Business Hours", callback_data="faq_hours")],
        [InlineKeyboardButton("💰 Pricing & Services", callback_data="faq_pricing")],
        [InlineKeyboardButton("📍 Location & Parking", callback_data="faq_location")],
        [InlineKeyboardButton("« Back to Main Menu", callback_data="menu_main")],
    ]

    if data == "faq_hours":
        answer = "🕒 <b>Business Hours:</b>\nMonday – Saturday: 9:00 AM – 8:00 PM\nSunday: 10:00 AM – 6:00 PM"
    elif data == "faq_pricing":
        answer = "💰 <b>Pricing &amp; Services:</b>\n• Standard Consultation / Haircut: $45\n• Premium Styling &amp; Spa: $85\n• Quick Check-in / Express Service: $30"
    elif data == "faq_location":
        answer = "📍 <b>Location:</b>\n123 Innovation Street, Tech City. Free parking available right behind the building."
    else:
        return await menu_callback(update, context)

    await query.edit_message_text(
        f"{answer}\n\nSelect another question or return to main menu:",
        reply_markup=InlineKeyboardMarkup(keyboard),
        parse_mode=ParseMode.HTML,
    )
    return FAQ_CHOICE


async def booking_name(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Capture customer name during booking."""
    if not update.message or not update.message.text:
        message = update.message or update.effective_message
        if message:
            await message.reply_text(TEXT_ONLY_MSG)
        return BOOKING_NAME

    text = update.message.text.strip()
    if not text or len(text) < 2:
        await update.message.reply_text("Please enter a valid full name:")
        return BOOKING_NAME

    context.user_data["booking_name"] = text
    
    keyboard = [
        [InlineKeyboardButton("Standard Consultation ($45)", callback_data="srv_standard")],
        [InlineKeyboardButton("Premium Styling ($85)", callback_data="srv_premium")],
        [InlineKeyboardButton("Express Service ($30)", callback_data="srv_express")],
    ]
    await update.message.reply_text(
        f"Thank you, {html.escape(text)}.\n\nPlease choose the service you would like to book:",
        reply_markup=InlineKeyboardMarkup(keyboard),
    )
    return BOOKING_SERVICE


async def booking_service_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Capture selected service."""
    query = update.callback_query
    await query.answer()
    data = query.data

    services = {
        "srv_standard": "Standard Consultation ($45)",
        "srv_premium": "Premium Styling ($85)",
        "srv_express": "Express Service ($30)",
    }
    selected_service = services.get(data, "Standard Consultation ($45)")
    context.user_data["booking_service"] = selected_service

    await query.edit_message_text(
        f"Selected Service: <b>{selected_service}</b>.\n\n"
        "Please enter your preferred Date and Time (e.g., 'Tomorrow at 3 PM' or 'Dec 20 at 10:00 AM'):",
        parse_mode=ParseMode.HTML,
    )
    return BOOKING_DATETIME


async def booking_datetime(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Capture date/time and present confirmation summary."""
    if not update.message or not update.message.text:
        message = update.message or update.effective_message
        if message:
            await message.reply_text(TEXT_ONLY_MSG)
        return BOOKING_DATETIME

    text = update.message.text.strip()
    if not text or len(text) < 3:
        await update.message.reply_text("Please enter a valid date and time (e.g., 'Tomorrow at 2 PM'):")
        return BOOKING_DATETIME

    context.user_data["booking_datetime"] = text

    name = context.user_data.get("booking_name")
    service = context.user_data.get("booking_service")
    dt = text

    summary = (
        "📋 <b>Booking Summary</b>\n\n"
        f"• Name: {html.escape(name or '')}\n"
        f"• Service: {service}\n"
        f"• Date/Time: {html.escape(dt)}\n\n"
        "Please confirm your booking:"
    )

    keyboard = [
        [InlineKeyboardButton("✅ Confirm Booking", callback_data="confirm_yes")],
        [InlineKeyboardButton("❌ Cancel", callback_data="confirm_no")],
    ]
    await update.message.reply_text(summary, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode=ParseMode.HTML)
    return BOOKING_CONFIRM


async def booking_confirm_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Finalize booking, notify owner, and confirm to user."""
    query = update.callback_query
    await query.answer()
    data = query.data

    if data == "confirm_no":
        await query.edit_message_text("Booking cancelled. Send /start whenever you're ready to begin again.")
        context.user_data.clear()
        return ConversationHandler.END

    name = context.user_data.get("booking_name")
    service = context.user_data.get("booking_service")
    dt = context.user_data.get("booking_datetime")
    user = update.effective_user

    # Confirm to user
    await query.edit_message_text(
        "🎉 <b>Booking Confirmed!</b>\n\n"
        "Thank you! Your request has been sent to the business owner. We will contact you shortly to confirm.\n\n"
        "Send /start to return to the main menu.",
        parse_mode=ParseMode.HTML,
    )

    # Notify owner if OWNER_CHAT_ID is set
    if OWNER_CHAT_ID:
        try:
            owner_message = (
                "🔔 <b>New Booking Request!</b>\n\n"
                f"• Customer: {html.escape(name or '')} (@{html.escape(user.username or 'N/A')}, ID: {user.id})\n"
                f"• Service: {service}\n"
                f"• Date/Time: {html.escape(dt or '')}"
            )
            await context.bot.send_message(
                chat_id=OWNER_CHAT_ID, text=owner_message, parse_mode=ParseMode.HTML
            )
            logger.info("Forwarded booking notification to owner chat ID %s", OWNER_CHAT_ID)
        except Exception as e:
            logger.error("Failed to notify owner: %s", e)

    context.user_data.clear()
    return ConversationHandler.END


async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Cancel conversation."""
    message = update.message or update.effective_message
    if message:
        await message.reply_text("Action cancelled. Send /start to restart.")
    context.user_data.clear()
    return ConversationHandler.END


async def fallback_text(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Handle unexpected text outside flows."""
    if not update.message or not update.message.text:
        message = update.message or update.effective_message
        if message:
            await message.reply_text(TEXT_ONLY_MSG)
        return SELECTING_ACTION
    await update.message.reply_text("Please use the menu buttons or send /start to open the main menu.")
    return SELECTING_ACTION


def main() -> None:
    """Run the bot."""
    if not BOT_TOKEN:
        logger.error("TELEGRAM_BOT_TOKEN environment variable is not set!")
        print("Error: TELEGRAM_BOT_TOKEN environment variable is not set.")
        return

    application = Application.builder().token(BOT_TOKEN).build()

    conv_handler = ConversationHandler(
        entry_points=[CommandHandler("start", start)],
        states={
            SELECTING_ACTION: [
                CallbackQueryHandler(menu_callback, pattern="^menu_"),
                CommandHandler("start", start),
            ],
            FAQ_CHOICE: [
                CallbackQueryHandler(faq_callback, pattern="^faq_"),
                CallbackQueryHandler(menu_callback, pattern="^menu_"),
            ],
            BOOKING_NAME: [
                MessageHandler(~filters.COMMAND, booking_name),
                CommandHandler("cancel", cancel),
            ],
            BOOKING_SERVICE: [
                CallbackQueryHandler(booking_service_callback, pattern="^srv_"),
            ],
            BOOKING_DATETIME: [
                MessageHandler(~filters.COMMAND, booking_datetime),
                CommandHandler("cancel", cancel),
            ],
            BOOKING_CONFIRM: [
                CallbackQueryHandler(booking_confirm_callback, pattern="^confirm_"),
            ],
        },
        fallbacks=[CommandHandler("cancel", cancel), CommandHandler("start", start)],
    )

    application.add_handler(conv_handler)
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, fallback_text))

    logger.info("Starting Bot Start Telegram bot...")
    application.run_polling()


if __name__ == "__main__":
    main()
