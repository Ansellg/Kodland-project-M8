# Customer Service & PC Builder Discord Bot

This project was created as a project for **Kodland** and is **open for anyone to use**, modify, and learn from.

It acts as a self-service customer service and PC hardware assistant bot on Discord—answering common store FAQs, showing randomized product details and DDR RAM stock (DDR2–DDR5, excluding DDR1), and letting users pick their own parts in an interactive PC builder with compatibility checks and recommended PSU wattage.

---

## Features

- **`$help` (`$function`, `$commands`)**: Displays a quick guide to available bot commands.
- **`$products` (`$catalog`, `$shop`)**: Interactive buttons for **RAM (DDR + Stock)**, **CPU**, **GPU**, **PSU**, **Motherboard**, **Storage**, and the **Custom PC Builder**.
  - Inside **RAM**, buttons combine DDR generations (`DDR2`, `DDR3`, `DDR4`, `DDR5` — no `DDR1`) with stock counts, plus a **Continuous Stock** button to cycle and refresh stock numbers.
- **`$builder` (`$build`, `$pcbuild`)**: Pick-your-own-part dropdown menus with automatic price calculation, CPU socket & RAM DDR compatibility checks, and **Recommended PSU Power** calculation.
- **`$pc_parts` (`$parts`, `$hardware`)**: Lists supported PC components and keywords.
- **`$faq`**: Shows answers to common questions (shipping, payments, returns, hours).
- **`$store` (`$info`)**: Displays store information and operating hours.
- **Auto-Replies**: Automatically responds to common FAQ or PC part keywords in regular chat messages.

---

## Setup & Requirements

1. **Install Python & `discord.py`**:
   Make sure you have Python 3.10+ installed, then install `discord.py`:
   ```bash
   pip install discord.py
   ```

2. **Enable Message Content Intent**:
   In the [Discord Developer Portal](https://discord.com/developers/applications), select your application -> **Bot** -> enable **Message Content Intent**.

3. **Add Your Discord Bot Token (Important!)**:
   Before running the bot, you **must** put your own Discord Bot Developer Token into the program:
   - Either set the `BOT_TOKEN` environment variable, or
   - Replace `BOT_TOKEN` in `config.py` with your token from the Discord Developer Portal.

   *(Tip: Never share your real bot token publicly on GitHub. If a token is ever exposed, reset it immediately in the Discord Developer Portal.)*

4. **Run the Bot**:
   ```bash
   python bot.py
   ```

---

## Project Origin & Usage

- **Made for:** Kodland project
- **Usage:** Open for anyone to use, run, and customize for their own Discord servers or learning projects.