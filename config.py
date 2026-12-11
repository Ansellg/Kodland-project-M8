import os

BOT_TOKEN = os.getenv("BOT_TOKEN", "INSERT TOKEN HERE")
PREFIX = "$"
DB_NAME = "database.db"

STORE_INFO = {
    "name": "Everything You Can Buy",
    "description": (
        "An all-in-one online store offering daily essentials, PC hardware, "
        "electronics, fashion, and hobby gear with fast shipping and "
        "reliable customer support."
    ),
    "operating_hours": "Website: 24/7\nSpecialist Support: 08:00 AM - 09:00 PM",
    "departments": (
        "• Programmer — Handles website bugs, system errors, and payment issues\n"
        "• Sales Department — Handles stock availability, product specs, and orders"
    ),
}