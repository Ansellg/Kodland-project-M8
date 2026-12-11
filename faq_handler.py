import random

FAQ_LIST = [
    {
        "topic": "Operating Hours",
        "keywords": ["hours", "operating", "open", "when open", "support hours"],
        "answer": (
            "Our website accepts orders 24/7. "
            "Self-service product lookup and custom PC building are available anytime right here!"
        ),
    },
    {
        "topic": "Shipping Costs",
        "keywords": ["shipping", "free shipping", "delivery fee", "shipping cost"],
        "answer": "Free standard shipping is available on orders above $25.",
    },
    {
        "topic": "Payment Methods",
        "keywords": ["payment", "pay", "card", "credit", "debit", "e-wallet", "paypal"],
        "answer": "We support major credit/debit cards, PayPal, bank transfers, and popular digital wallets.",
    },
    {
        "topic": "Delivery & Tracking",
        "keywords": ["delivery", "ship", "arrive", "estimate", "tracking"],
        "answer": "Orders placed before 03:00 PM ship the same day. Estimated delivery is 1–3 business days.",
    },
    {
        "topic": "Returns & Refunds",
        "keywords": ["return", "refund", "exchange", "damaged", "broken"],
        "answer": "Returns are accepted within 7 days of delivery when accompanied by an unboxing video.",
    },
]

# DDR1 is excluded; capacities go up to 128GB depending on DDR generation.
RAM_DDR_CATALOG = {
    "DDR2": {"max_gb": 8, "speeds": ["667MHz", "800MHz", "1066MHz"], "base_stock": 6},
    "DDR3": {"max_gb": 32, "speeds": ["1333MHz", "1600MHz", "1866MHz", "2133MHz"], "base_stock": 14},
    "DDR4": {"max_gb": 64, "speeds": ["2666MHz", "3200MHz", "3600MHz", "4000MHz"], "base_stock": 28},
    "DDR5": {"max_gb": 128, "speeds": ["4800MHz", "5600MHz", "6000MHz", "6400MHz", "7200MHz"], "base_stock": 19},
}

RANDOM_PRODUCT_TIPS = [
    "Tip: Always match your RAM DDR generation (DDR4 vs DDR5) to your motherboard.",
    "Warehouse Note: Fresh batch arrived today with anti-static sealed packaging.",
    "Power Tip: Leave at least 150W of extra PSU headroom for future upgrades.",
    "Builder Tip: Use $builder to mix and match your own parts and verify compatibility!",
    "Thermal Tip: Pair high-wattage CPUs and GPUs with good case airflow.",
    "Storage Tip: Put your OS and favorite games on an NVMe SSD for fastest load times.",
]

PSU_TIERS = [450, 550, 600, 650, 750, 850, 1000, 1200]

# Expanded pick-your-own parts catalog for the Custom PC Builder (10 items per category)
BUILDER_PARTS = {
    "cpu": [
        {"id": "cpu_r5_3600", "name": "AMD Ryzen 5 3600", "price": 89, "socket": "AM4", "watts": 65},
        {"id": "cpu_r5_5500", "name": "AMD Ryzen 5 5500", "price": 99, "socket": "AM4", "watts": 65},
        {"id": "cpu_r5_5600", "name": "AMD Ryzen 5 5600", "price": 135, "socket": "AM4", "watts": 65},
        {"id": "cpu_r7_5700x3d", "name": "AMD Ryzen 7 5700X3D", "price": 219, "socket": "AM4", "watts": 105},
        {"id": "cpu_r5_7600", "name": "AMD Ryzen 5 7600", "price": 199, "socket": "AM5", "watts": 65},
        {"id": "cpu_r7_7700x", "name": "AMD Ryzen 7 7700X", "price": 299, "socket": "AM5", "watts": 105},
        {"id": "cpu_r7_7800x3d", "name": "AMD Ryzen 7 7800X3D", "price": 389, "socket": "AM5", "watts": 120},
        {"id": "cpu_i5_12400f", "name": "Intel Core i5-12400F", "price": 129, "socket": "LGA1700", "watts": 65},
        {"id": "cpu_i5_14600k", "name": "Intel Core i5-14600K", "price": 299, "socket": "LGA1700", "watts": 180},
        {"id": "cpu_u7_265k", "name": "Intel Core Ultra 7 265K", "price": 399, "socket": "LGA1851", "watts": 125},
    ],
    "motherboard": [
        {"id": "mb_a520m", "name": "A520M Entry Micro-ATX (AM4 / DDR4)", "price": 79, "socket": "AM4", "ddr": "DDR4"},
        {"id": "mb_b550m", "name": "B550M Micro-ATX (AM4 / DDR4)", "price": 109, "socket": "AM4", "ddr": "DDR4"},
        {"id": "mb_b550_atx", "name": "B550 Gaming ATX (AM4 / DDR4)", "price": 149, "socket": "AM4", "ddr": "DDR4"},
        {"id": "mb_b650m", "name": "B650M Wi-Fi (AM5 / DDR5)", "price": 159, "socket": "AM5", "ddr": "DDR5"},
        {"id": "mb_b650_atx", "name": "B650 Gaming ATX Wi-Fi (AM5 / DDR5)", "price": 199, "socket": "AM5", "ddr": "DDR5"},
        {"id": "mb_x670e", "name": "X670E Creator/Gaming ATX (AM5 / DDR5)", "price": 279, "socket": "AM5", "ddr": "DDR5"},
        {"id": "mb_h610m_d4", "name": "H610M DDR4 Micro-ATX (LGA1700 / DDR4)", "price": 89, "socket": "LGA1700", "ddr": "DDR4"},
        {"id": "mb_b760m_d4", "name": "B760M DDR4 Wi-Fi (LGA1700 / DDR4)", "price": 139, "socket": "LGA1700", "ddr": "DDR4"},
        {"id": "mb_z790_d5", "name": "Z790 DDR5 ATX Wi-Fi (LGA1700 / DDR5)", "price": 229, "socket": "LGA1700", "ddr": "DDR5"},
        {"id": "mb_z890_d5", "name": "Z890 DDR5 ATX Wi-Fi (LGA1851 / DDR5)", "price": 269, "socket": "LGA1851", "ddr": "DDR5"},
    ],
    "ram": [
        {"id": "ram_d2_4", "name": "4GB (2x2GB) DDR2 800MHz", "price": 22, "ddr": "DDR2"},
        {"id": "ram_d2_8", "name": "8GB (2x4GB) DDR2 800MHz", "price": 38, "ddr": "DDR2"},
        {"id": "ram_d3_8", "name": "8GB (2x4GB) DDR3 1600MHz", "price": 24, "ddr": "DDR3"},
        {"id": "ram_d3_16", "name": "16GB (2x8GB) DDR3 1600MHz", "price": 35, "ddr": "DDR3"},
        {"id": "ram_d4_16", "name": "16GB (2x8GB) DDR4 3200MHz", "price": 45, "ddr": "DDR4"},
        {"id": "ram_d4_32", "name": "32GB (2x16GB) DDR4 3600MHz", "price": 75, "ddr": "DDR4"},
        {"id": "ram_d4_64", "name": "64GB (2x32GB) DDR4 3200MHz", "price": 135, "ddr": "DDR4"},
        {"id": "ram_d5_32", "name": "32GB (2x16GB) DDR5 5600MHz", "price": 105, "ddr": "DDR5"},
        {"id": "ram_d5_64", "name": "64GB (2x32GB) DDR5 6000MHz", "price": 195, "ddr": "DDR5"},
        {"id": "ram_d5_128", "name": "128GB (4x32GB) DDR5 5200MHz", "price": 349, "ddr": "DDR5"},
    ],
    "gpu": [
        {"id": "gpu_arc_a580", "name": "Intel Arc A580 8GB", "price": 179, "watts": 185},
        {"id": "gpu_arc_b580", "name": "Intel Arc B580 12GB", "price": 249, "watts": 190},
        {"id": "gpu_3060_12", "name": "NVIDIA RTX 3060 12GB", "price": 269, "watts": 170},
        {"id": "gpu_4060", "name": "NVIDIA RTX 4060 8GB", "price": 299, "watts": 115},
        {"id": "gpu_4060ti_16", "name": "NVIDIA RTX 4060 Ti 16GB", "price": 449, "watts": 165},
        {"id": "gpu_6650xt", "name": "AMD Radeon RX 6650 XT 8GB", "price": 229, "watts": 176},
        {"id": "gpu_7600xt", "name": "AMD Radeon RX 7600 XT 16GB", "price": 319, "watts": 190},
        {"id": "gpu_7700xt", "name": "AMD Radeon RX 7700 XT 12GB", "price": 399, "watts": 245},
        {"id": "gpu_4070s", "name": "NVIDIA RTX 4070 Super 12GB", "price": 599, "watts": 220},
        {"id": "gpu_4080s", "name": "NVIDIA RTX 4080 Super 16GB", "price": 999, "watts": 320},
    ],
    "storage": [
        {"id": "ssd_256_nvme", "name": "256GB NVMe PCIe 3.0 SSD", "price": 29, "watts": 5},
        {"id": "ssd_500_nvme", "name": "500GB NVMe Gen4 SSD", "price": 45, "watts": 6},
        {"id": "ssd_1tb_nvme", "name": "1TB NVMe Gen4 SSD", "price": 75, "watts": 7},
        {"id": "ssd_2tb_nvme", "name": "2TB NVMe Gen4 SSD", "price": 135, "watts": 8},
        {"id": "ssd_4tb_nvme", "name": "4TB NVMe Gen4 SSD", "price": 259, "watts": 10},
        {"id": "ssd_2tb_gen5", "name": "2TB NVMe Gen5 High-Speed SSD", "price": 219, "watts": 12},
        {"id": "ssd_500_sata", "name": "500GB 2.5\" SATA SSD", "price": 35, "watts": 4},
        {"id": "ssd_1tb_sata", "name": "1TB 2.5\" SATA SSD", "price": 62, "watts": 4},
        {"id": "hdd_2tb", "name": "2TB 7200RPM Desktop HDD", "price": 54, "watts": 8},
        {"id": "hdd_8tb", "name": "8TB Archive Desktop HDD", "price": 149, "watts": 10},
    ],
    "psu": [
        {"id": "psu_450", "name": "450W 80+ Bronze", "price": 42, "max_watts": 450},
        {"id": "psu_550", "name": "550W 80+ Bronze", "price": 55, "max_watts": 550},
        {"id": "psu_600_g", "name": "600W 80+ Gold", "price": 72, "max_watts": 600},
        {"id": "psu_650_g", "name": "650W 80+ Gold", "price": 85, "max_watts": 650},
        {"id": "psu_750_m", "name": "750W 80+ Gold Modular", "price": 105, "max_watts": 750},
        {"id": "psu_750_atx3", "name": "750W 80+ Gold ATX 3.0", "price": 119, "max_watts": 750},
        {"id": "psu_850_atx3", "name": "850W 80+ Gold ATX 3.0", "price": 135, "max_watts": 850},
        {"id": "psu_850_plat", "name": "850W 80+ Platinum Modular", "price": 165, "max_watts": 850},
        {"id": "psu_1000_atx3", "name": "1000W 80+ Gold ATX 3.0", "price": 179, "max_watts": 1000},
        {"id": "psu_1200_plat", "name": "1200W 80+ Platinum ATX 3.1", "price": 249, "max_watts": 1200},
    ],
}

INFO_PC_PARTS = [
    {
        "key": "cpu",
        "topic": "CPU (Processor)",
        "keywords": ["cpu", "processor", "intel", "amd", "ryzen", "core", "ultra"],
        "summary": "CPUs handle core compute tasks, gaming frame rates, and productivity workloads.",
        "models": [p["name"] for p in BUILDER_PARTS["cpu"]],
    },
    {
        "key": "gpu",
        "topic": "GPU (Graphics Card)",
        "keywords": ["gpu", "vga", "graphics", "rtx", "gtx", "radeon", "arc"],
        "summary": "GPUs power gaming visuals, ray tracing, video editing, and 3D rendering.",
        "models": [p["name"] for p in BUILDER_PARTS["gpu"]],
    },
    {
        "key": "ram",
        "topic": "RAM (Memory)",
        "keywords": ["ram", "memory", "ddr2", "ddr3", "ddr4", "ddr5", "stick"],
        "summary": "Available types: DDR2, DDR3, DDR4, and DDR5 (no DDR1), up to 128GB.",
        "models": [p["name"] for p in BUILDER_PARTS["ram"]],
    },
    {
        "key": "psu",
        "topic": "PSU (Power Supply Unit)",
        "keywords": ["psu", "power supply", "watt", "450w", "550w", "650w", "750w", "850w", "1000w", "80+"],
        "summary": "PSUs deliver clean, regulated power from 450W to 1200W with 80+ efficiency ratings.",
        "models": [p["name"] for p in BUILDER_PARTS["psu"]],
    },
    {
        "key": "motherboard",
        "topic": "Motherboard",
        "keywords": ["motherboard", "mainboard", "mobo", "a520", "b550", "b650", "b760", "z790", "z890", "x670"],
        "summary": "Motherboards connect your CPU, RAM, storage, and GPU. Match socket and DDR type!",
        "models": [p["name"] for p in BUILDER_PARTS["motherboard"]],
    },
    {
        "key": "storage",
        "topic": "Storage (SSD / NVMe / HDD)",
        "keywords": ["ssd", "hdd", "nvme", "m.2", "hard drive", "storage", "500gb", "1tb", "2tb", "4tb", "8tb"],
        "summary": "Fast NVMe M.2 SSDs accelerate OS boot and game loads, while SATA SSDs & HDDs add bulk storage.",
        "models": [p["name"] for p in BUILDER_PARTS["storage"]],
    },
]


def generate_random_stock_map() -> dict:
    stock_map = {}
    for ddr_type, info in RAM_DDR_CATALOG.items():
        low = max(1, info["base_stock"] - 5)
        high = info["base_stock"] + 12
        stock_map[ddr_type] = random.randint(low, high)
    return stock_map


def format_ram_ddr_overview(stock_map: dict) -> str:
    lines = []
    for ddr_type, info in RAM_DDR_CATALOG.items():
        stock = stock_map.get(ddr_type, 0)
        speeds_str = ", ".join(info["speeds"])
        lines.append(
            f"• **{ddr_type}** — Up to **{info['max_gb']}GB** | Speeds: *{speeds_str}* | Stock: **{stock} units**"
        )
    return "\n".join(lines)


def build_random_part_detail(part_key: str) -> dict | None:
    part = next((item for item in INFO_PC_PARTS if item["key"] == part_key), None)
    if not part:
        return None
    return {
        "topic": part["topic"],
        "summary": part["summary"],
        "featured_model": random.choice(part["models"]),
        "price": random.randint(25, 999),
        "stock": random.randint(2, 40),
        "tip": random.choice(RANDOM_PRODUCT_TIPS),
    }


def get_recommended_psu_info(selections: dict) -> dict:
    """Estimates system load and snaps up to a standard PSU tier with ~25% headroom."""
    cpu = selections.get("cpu")
    gpu = selections.get("gpu")
    storage = selections.get("storage")
    ram = selections.get("ram")

    if not any(selections.values()):
        return {
            "est_watts": 0,
            "target_watts": 0,
            "recommended_tier": None,
            "label": "Select parts to see recommended PSU wattage",
        }

    ram_watts = 8 if ram else 0
    storage_watts = storage.get("watts", 6) if storage else 0
    board_and_fans_watts = 85 if (cpu or gpu or ram or storage) else 0

    est_watts = (
        (cpu["watts"] if cpu else 0)
        + (gpu["watts"] if gpu else 0)
        + ram_watts
        + storage_watts
        + board_and_fans_watts
    )
    target_watts = int(est_watts * 1.25)

    recommended_tier = next((tier for tier in PSU_TIERS if tier >= target_watts), PSU_TIERS[-1])
    return {
        "est_watts": est_watts,
        "target_watts": target_watts,
        "recommended_tier": recommended_tier,
        "label": f"**{recommended_tier}W** *(Est. draw: ~{est_watts}W | Safe target w/ headroom: ~{target_watts}W)*",
    }


def evaluate_custom_build(selections: dict) -> tuple[int, list[str], dict]:
    """Calculates total price, checks compatibility, and computes recommended PSU power."""
    total_price = sum(part["price"] for part in selections.values() if part)
    psu_info = get_recommended_psu_info(selections)
    issues = []

    cpu = selections.get("cpu")
    mobo = selections.get("motherboard")
    ram = selections.get("ram")
    psu = selections.get("psu")

    if cpu and mobo and cpu["socket"] != mobo["socket"]:
        issues.append(
            f"❌ **Socket Mismatch:** {cpu['name']} uses **{cpu['socket']}**, but {mobo['name']} is **{mobo['socket']}**."
        )

    if mobo and ram and mobo["ddr"] != ram["ddr"]:
        issues.append(
            f"❌ **RAM Mismatch:** {mobo['name']} requires **{mobo['ddr']}**, but you selected **{ram['ddr']}**."
        )

    rec_tier = psu_info["recommended_tier"]
    if psu and rec_tier and psu["max_watts"] < rec_tier:
        issues.append(
            f"⚠️ **PSU Below Recommended:** Recommended is **{rec_tier}W**, "
            f"but you selected **{psu['name']}** ({psu['max_watts']}W)."
        )

    return total_price, issues, psu_info


def find_faq_answer(message: str):
    msg_lower = message.lower()
    for item in FAQ_LIST:
        for keyword in item["keywords"]:
            if keyword in msg_lower:
                return item["topic"], item["answer"]
    return None


def find_pc_part_info(message: str):
    msg_lower = message.lower()
    for item in INFO_PC_PARTS:
        for keyword in item["keywords"]:
            if keyword in msg_lower:
                detail = build_random_part_detail(item["key"])
                formatted = (
                    f"{detail['summary']}\n\n"
                    f"**Featured Pick:** {detail['featured_model']} (~${detail['price']})\n"
                    f"**Current Stock:** {detail['stock']} units\n"
                    f"*{detail['tip']}*"
                )
                return item["topic"], formatted
    return None


def get_all_faq() -> list:
    return FAQ_LIST


def get_all_pc_parts() -> list:
    return INFO_PC_PARTS