import discord
from discord.ext import commands

import config
import faq_handler
import ui_views

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(
    command_prefix=config.PREFIX,
    intents=intents,
    case_insensitive=True,
    help_command=None,
)


@bot.event
async def on_ready():
    print(f"Bot {bot.user} is online!")


@bot.event
async def on_message(message: discord.Message):
    if message.author.bot:
        return

    if message.content.startswith(config.PREFIX):
        await bot.process_commands(message)
        return

    faq_result = faq_handler.find_faq_answer(message.content)
    if faq_result:
        topic, answer = faq_result
        embed = discord.Embed(
            title=f"Auto Info: {topic}",
            description=answer,
            color=discord.Color.gold(),
        )
        embed.set_footer(text=f"Type {config.PREFIX}help to see all commands")
        await message.reply(embed=embed)
        return

    part_result = faq_handler.find_pc_part_info(message.content)
    if part_result:
        topic, info_text = part_result
        embed = discord.Embed(
            title=f"PC Part Guide: {topic}",
            description=info_text,
            color=discord.Color.blue(),
        )
        embed.set_footer(text=f"Browse stock with {config.PREFIX}products or build a PC with {config.PREFIX}builder")
        await message.reply(embed=embed)


@bot.command(name="help", aliases=["function", "commands"])
async def cmd_help(ctx):
    await ctx.send(embed=ui_views.build_help_embed())


@bot.command(name="store", aliases=["info"])
async def cmd_store(ctx):
    await ctx.send(embed=ui_views.build_store_embed())


@bot.command(name="faq")
async def cmd_faq(ctx):
    await ctx.send(embed=ui_views.build_faq_embed())


@bot.command(name="products", aliases=["catalog", "shop"])
async def cmd_products(ctx):
    embed = discord.Embed(
        title="Store Products Menu",
        description=(
            "Select a product category below to view details, randomized info, and stock:\n"
            "• **RAM (DDR + Stock)** — View DDR2–DDR5 (no DDR1), capacities up to 128GB, and continuous stock\n"
            "• **CPU, GPU, PSU, Motherboard, Storage** — View specs, random picks, and stock\n"
            "• **Custom PC Builder** — Pick your own parts and check compatibility"
        ),
        color=discord.Color.blurple(),
    )
    await ctx.send(embed=embed, view=ui_views.ProductSelectionView())


@bot.command(name="builder", aliases=["build", "pcbuild"])
async def cmd_builder(ctx):
    builder = ui_views.CustomPcBuilderView()
    await ctx.send(embed=builder.build_embed(), view=builder)


@bot.command(name="pc_parts", aliases=["parts", "hardware"])
async def cmd_pc_parts(ctx):
    await ctx.send(embed=ui_views.build_pc_parts_embed())


if __name__ == "__main__":
    bot.run(config.BOT_TOKEN)