import discord
from config import PREFIX, STORE_INFO
from faq_handler import (
    BUILDER_PARTS,
    RAM_DDR_CATALOG,
    build_random_part_detail,
    evaluate_custom_build,
    format_ram_ddr_overview,
    generate_random_stock_map,
    get_all_faq,
    get_all_pc_parts,
)


def build_help_embed() -> discord.Embed:
    embed = discord.Embed(
        title="Store Assistant Command Guide",
        description="Chat naturally for instant FAQ & hardware answers, or use these self-service commands:",
        color=discord.Color.teal(),
    )
    embed.add_field(
        name="Available Commands",
        value=(
            f"`{PREFIX}help` — Show this command guide\n"
            f"`{PREFIX}products` — Browse RAM (DDR2–DDR5 + continuous stock), CPU, GPU, PSU, Motherboard & Storage\n"
            f"`{PREFIX}builder` — Pick your own PC parts, check live compatibility & see recommended PSU power\n"
            f"`{PREFIX}pc_parts` — List all supported PC components and keywords\n"
            f"`{PREFIX}faq` — View shipping, payment, and return policies\n"
            f"`{PREFIX}store` — View store info and hours"
        ),
        inline=False,
    )
    embed.set_footer(text=f"{STORE_INFO['name']} • Self-Service Bot")
    return embed


def build_store_embed() -> discord.Embed:
    embed = discord.Embed(
        title=f"About Store: {STORE_INFO['name']}",
        description=STORE_INFO["description"],
        color=discord.Color.teal(),
    )
    embed.add_field(name="Operating Hours", value=STORE_INFO["operating_hours"], inline=False)
    embed.add_field(
        name="Quick Start",
        value=(
            f"• Type `{PREFIX}products` to check live stock and specs\n"
            f"• Type `{PREFIX}builder` to pick your own PC parts & verify compatibility\n"
            f"• Type `{PREFIX}faq` for shipping & payment info"
        ),
        inline=False,
    )
    return embed


def build_faq_embed() -> discord.Embed:
    embed = discord.Embed(
        title="Frequently Asked Questions (FAQ)",
        description="Instant answers to common customer questions:",
        color=discord.Color.gold(),
    )
    for item in get_all_faq():
        embed.add_field(name=f"❓ {item['topic']}", value=item["answer"], inline=False)
    embed.set_footer(text=f"Want to build a custom PC? Type {PREFIX}builder")
    return embed


def build_pc_parts_embed() -> discord.Embed:
    embed = discord.Embed(
        title="PC Components & Parts Directory",
        description=f"Use `{PREFIX}products` for live stock or `{PREFIX}builder` to configure your own PC:",
        color=discord.Color.dark_purple(),
    )
    for item in get_all_pc_parts():
        keywords_formatted = ", ".join(f"`{kw}`" for kw in item["keywords"])
        embed.add_field(name=item["topic"], value=f"Keywords: {keywords_formatted}", inline=False)
    embed.set_footer(text=f"{STORE_INFO['name']} • Hardware Catalog")
    return embed


def build_ram_embed(stock_map: dict, active_ddr: str | None = None) -> discord.Embed:
    embed = discord.Embed(
        title="RAM (Memory) — DDR Types, Max Capacity & Stock",
        description=(
            "Available generations: **DDR2, DDR3, DDR4, and DDR5** *(DDR1 is not carried)*.\n"
            "Click a DDR button to view combined type & stock, or press **Continuous Stock** to refresh counts."
        ),
        color=discord.Color.green(),
    )
    embed.add_field(
        name="DDR Types + Max GB + Stock",
        value=format_ram_ddr_overview(stock_map),
        inline=False,
    )

    if active_ddr and active_ddr in RAM_DDR_CATALOG:
        info = RAM_DDR_CATALOG[active_ddr]
        current_stock = stock_map.get(active_ddr, 0)
        embed.add_field(
            name=f"Selected: {active_ddr} + Live Stock",
            value=(
                f"**Generation:** {active_ddr}\n"
                f"**Max Capacity:** Up to **{info['max_gb']}GB**\n"
                f"**Supported Speeds:** {', '.join(info['speeds'])}\n"
                f"**Combined Stock:** **{current_stock} units** available"
            ),
            inline=False,
        )

    embed.set_footer(text="Click 'Continuous Stock' to cycle and refresh DDR stock numbers.")
    return embed


class RamInteractiveView(discord.ui.View):
    def __init__(self, stock_map: dict | None = None):
        super().__init__(timeout=180)
        self.stock_map = stock_map or generate_random_stock_map()
        self.active_ddr: str | None = None
        self._rebuild_buttons()

    def _rebuild_buttons(self):
        self.clear_items()

        for ddr_type in RAM_DDR_CATALOG:
            stock = self.stock_map.get(ddr_type, 0)
            btn = discord.ui.Button(
                label=f"{ddr_type} • Stock: {stock}",
                style=discord.ButtonStyle.primary if self.active_ddr == ddr_type else discord.ButtonStyle.secondary,
                custom_id=f"ram_ddr_{ddr_type.lower()}",
            )
            btn.callback = self._make_ddr_callback(ddr_type)
            self.add_item(btn)

        continuous_btn = discord.ui.Button(
            label="Continuous Stock",
            style=discord.ButtonStyle.success,
            emoji="🔄",
            custom_id="ram_continuous_stock",
        )
        continuous_btn.callback = self._continuous_stock_callback
        self.add_item(continuous_btn)

        back_btn = discord.ui.Button(
            label="All Products",
            style=discord.ButtonStyle.danger,
            emoji="⬅️",
            custom_id="ram_back_to_products",
        )
        back_btn.callback = self._back_callback
        self.add_item(back_btn)

    def _make_ddr_callback(self, ddr_type: str):
        async def callback(interaction: discord.Interaction):
            self.active_ddr = ddr_type
            delta = (hash((ddr_type, self.stock_map[ddr_type])) % 3) - 1
            self.stock_map[ddr_type] = max(1, self.stock_map[ddr_type] + delta)
            self._rebuild_buttons()
            await interaction.response.edit_message(
                embed=build_ram_embed(self.stock_map, active_ddr=self.active_ddr),
                view=self,
            )

        return callback

    async def _continuous_stock_callback(self, interaction: discord.Interaction):
        ddr_keys = list(RAM_DDR_CATALOG.keys())
        if self.active_ddr in ddr_keys:
            next_idx = (ddr_keys.index(self.active_ddr) + 1) % len(ddr_keys)
            self.active_ddr = ddr_keys[next_idx]
        else:
            self.active_ddr = ddr_keys[0]

        self.stock_map = generate_random_stock_map()
        self._rebuild_buttons()
        await interaction.response.edit_message(
            embed=build_ram_embed(self.stock_map, active_ddr=self.active_ddr),
            view=self,
        )

    async def _back_callback(self, interaction: discord.Interaction):
        embed = discord.Embed(
            title="Store Products Menu",
            description="Choose a product category below to see specs, randomized inventory info, and stock:",
            color=discord.Color.blurple(),
        )
        await interaction.response.edit_message(embed=embed, view=ProductSelectionView())


class PartSelectDropdown(discord.ui.Select):
    """Dropdown allowing customers to pick their own part for a category."""

    def __init__(self, category: str, placeholder: str, row: int, current_id: str | None = None):
        self.category = category
        options = []
        for item in BUILDER_PARTS[category]:
            options.append(
                discord.SelectOption(
                    label=f"{item['name']} (${item['price']})",
                    value=item["id"],
                    default=(item["id"] == current_id),
                )
            )
        super().__init__(placeholder=placeholder, min_values=1, max_values=1, options=options, row=row)

    async def callback(self, interaction: discord.Interaction):
        view: CustomPcBuilderView = self.view
        selected_id = self.values[0]
        chosen_part = next(p for p in BUILDER_PARTS[self.category] if p["id"] == selected_id)
        view.selections[self.category] = chosen_part
        view.refresh_components()
        await interaction.response.edit_message(embed=view.build_embed(), view=view)


class CustomPcBuilderView(discord.ui.View):
    """Self-service custom PC configurator with live price, PSU recommendation & compatibility checking."""

    def __init__(self):
        super().__init__(timeout=300)
        self.selections: dict[str, dict | None] = {
            "cpu": None,
            "motherboard": None,
            "ram": None,
            "gpu": None,
            "storage": None,
            "psu": None,
        }
        self.page = 1
        self.refresh_components()

    def build_embed(self) -> discord.Embed:
        total_price, issues, psu_info = evaluate_custom_build(self.selections)

        embed = discord.Embed(
            title="Custom PC Builder & Compatibility Checker",
            description=(
                "Pick your own parts using the dropdown menus below. "
                "Switch between **Core Parts** and **GPU / Storage / PSU** using the buttons."
            ),
            color=discord.Color.red() if issues else discord.Color.green(),
        )

        labels = {
            "cpu": "CPU",
            "motherboard": "Motherboard",
            "ram": "RAM",
            "gpu": "GPU",
            "storage": "Storage",
            "psu": "PSU",
        }
        for key, label in labels.items():
            part = self.selections[key]
            val = f"**{part['name']}** — `${part['price']}`" if part else "*Not selected*"
            embed.add_field(name=label, value=val, inline=True)

        embed.add_field(name="Estimated Total", value=f"**${total_price}**", inline=True)
        embed.add_field(name="Recommended PSU Power", value=psu_info["label"], inline=True)

        if issues:
            embed.add_field(name="Compatibility Warnings", value="\n".join(issues), inline=False)
        else:
            picked_count = sum(1 for v in self.selections.values() if v is not None)
            status_msg = (
                "✅ All selected parts are compatible!"
                if picked_count > 0
                else "Select parts from the dropdowns below to start building."
            )
            embed.add_field(name="Compatibility Status", value=status_msg, inline=False)

        embed.set_footer(text=f"Step {self.page}/2 • Click 'Print Build Summary' when finished")
        return embed

    def refresh_components(self):
        self.clear_items()

        if self.page == 1:
            self.add_item(
                PartSelectDropdown(
                    "cpu",
                    "1. Choose CPU...",
                    row=0,
                    current_id=self.selections["cpu"]["id"] if self.selections["cpu"] else None,
                )
            )
            self.add_item(
                PartSelectDropdown(
                    "motherboard",
                    "2. Choose Motherboard...",
                    row=1,
                    current_id=self.selections["motherboard"]["id"] if self.selections["motherboard"] else None,
                )
            )
            self.add_item(
                PartSelectDropdown(
                    "ram",
                    "3. Choose RAM (DDR2/DDR3/DDR4/DDR5)...",
                    row=2,
                    current_id=self.selections["ram"]["id"] if self.selections["ram"] else None,
                )
            )
        else:
            self.add_item(
                PartSelectDropdown(
                    "gpu",
                    "4. Choose GPU...",
                    row=0,
                    current_id=self.selections["gpu"]["id"] if self.selections["gpu"] else None,
                )
            )
            self.add_item(
                PartSelectDropdown(
                    "storage",
                    "5. Choose Storage...",
                    row=1,
                    current_id=self.selections["storage"]["id"] if self.selections["storage"] else None,
                )
            )
            self.add_item(
                PartSelectDropdown(
                    "psu",
                    "6. Choose PSU...",
                    row=2,
                    current_id=self.selections["psu"]["id"] if self.selections["psu"] else None,
                )
            )

        btn_page1 = discord.ui.Button(
            label="Core Parts (CPU/Mobo/RAM)",
            style=discord.ButtonStyle.primary if self.page == 1 else discord.ButtonStyle.secondary,
            row=3,
        )
        btn_page1.callback = self._go_page1
        self.add_item(btn_page1)

        btn_page2 = discord.ui.Button(
            label="GPU / Storage / PSU",
            style=discord.ButtonStyle.primary if self.page == 2 else discord.ButtonStyle.secondary,
            row=3,
        )
        btn_page2.callback = self._go_page2
        self.add_item(btn_page2)

        btn_summary = discord.ui.Button(label="Print Build Summary", style=discord.ButtonStyle.success, emoji="🧾", row=4)
        btn_summary.callback = self._print_summary
        self.add_item(btn_summary)

        btn_reset = discord.ui.Button(label="Reset", style=discord.ButtonStyle.danger, emoji="🗑️", row=4)
        btn_reset.callback = self._reset_build
        self.add_item(btn_reset)

    async def _go_page1(self, interaction: discord.Interaction):
        self.page = 1
        self.refresh_components()
        await interaction.response.edit_message(embed=self.build_embed(), view=self)

    async def _go_page2(self, interaction: discord.Interaction):
        self.page = 2
        self.refresh_components()
        await interaction.response.edit_message(embed=self.build_embed(), view=self)

    async def _reset_build(self, interaction: discord.Interaction):
        for k in self.selections:
            self.selections[k] = None
        self.refresh_components()
        await interaction.response.edit_message(embed=self.build_embed(), view=self)

    async def _print_summary(self, interaction: discord.Interaction):
        total_price, issues, psu_info = evaluate_custom_build(self.selections)
        lines = []
        for key, part in self.selections.items():
            if part:
                lines.append(f"• **{key.upper()}:** {part['name']} (`${part['price']}`)")
        if not lines:
            await interaction.response.send_message("Pick at least one part first!", ephemeral=True)
            return

        summary_text = (
            "\n".join(lines)
            + f"\n\n**Total Price:** `${total_price}`"
            + f"\n**Recommended PSU Power:** {psu_info['label']}"
        )
        if issues:
            summary_text += "\n\n**Warnings:**\n" + "\n".join(issues)
        else:
            summary_text += "\n\n✅ **Status:** Ready to order — all selected parts are compatible!"

        await interaction.response.send_message(summary_text, ephemeral=True)


class ProductSelectionView(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=180)

    @discord.ui.button(label="RAM (DDR + Stock)", style=discord.ButtonStyle.success, emoji="🧠", row=0)
    async def btn_ram(self, interaction: discord.Interaction, button: discord.ui.Button):
        stock_map = generate_random_stock_map()
        embed = build_ram_embed(stock_map)
        await interaction.response.edit_message(embed=embed, view=RamInteractiveView(stock_map))

    @discord.ui.button(label="CPU", style=discord.ButtonStyle.primary, emoji="⚙️", row=0)
    async def btn_cpu(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self._send_part_detail(interaction, "cpu")

    @discord.ui.button(label="GPU", style=discord.ButtonStyle.primary, emoji="🎮", row=0)
    async def btn_gpu(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self._send_part_detail(interaction, "gpu")

    @discord.ui.button(label="PSU", style=discord.ButtonStyle.secondary, emoji="🔌", row=1)
    async def btn_psu(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self._send_part_detail(interaction, "psu")

    @discord.ui.button(label="Motherboard", style=discord.ButtonStyle.secondary, emoji="🧩", row=1)
    async def btn_motherboard(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self._send_part_detail(interaction, "motherboard")

    @discord.ui.button(label="Storage", style=discord.ButtonStyle.secondary, emoji="💾", row=1)
    async def btn_storage(self, interaction: discord.Interaction, button: discord.ui.Button):
        await self._send_part_detail(interaction, "storage")

    @discord.ui.button(label="Custom PC Builder", style=discord.ButtonStyle.success, emoji="🛠️", row=2)
    async def btn_open_builder(self, interaction: discord.Interaction, button: discord.ui.Button):
        builder = CustomPcBuilderView()
        await interaction.response.edit_message(embed=builder.build_embed(), view=builder)

    async def _send_part_detail(self, interaction: discord.Interaction, part_key: str):
        detail = build_random_part_detail(part_key)
        if not detail:
            await interaction.response.send_message("Product details not found.", ephemeral=True)
            return

        embed = discord.Embed(
            title=detail["topic"],
            description=detail["summary"],
            color=discord.Color.blue(),
        )
        embed.add_field(name="Featured Item", value=detail["featured_model"], inline=True)
        embed.add_field(name="Estimated Price", value=f"${detail['price']}", inline=True)
        embed.add_field(name="Live Stock", value=f"{detail['stock']} units", inline=True)
        embed.add_field(name="Random Store Info", value=detail["tip"], inline=False)
        await interaction.response.edit_message(embed=embed, view=self)