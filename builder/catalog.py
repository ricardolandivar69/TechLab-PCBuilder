"""Catalogo demostrativo: precios de ejemplo en USD, NO precios de mercado."""

CATEGORIES = (
    ("cpu", "Procesador"),
    ("motherboard", "Placa madre"),
    ("ram", "Memoria RAM"),
    ("gpu", "Tarjeta grafica"),
    ("storage", "Almacenamiento"),
    ("psu", "Fuente de poder"),
    ("case", "Gabinete"),
)

CATALOG = {
    "cpu": [
        {"id": "ryzen_5600", "name": "AMD Ryzen 5 5600", "price": 115, "socket": "AM4", "watts": 65},
        {"id": "ryzen_7600", "name": "AMD Ryzen 5 7600", "price": 215, "socket": "AM5", "watts": 65},
        {"id": "i5_12400f", "name": "Intel Core i5-12400F", "price": 145, "socket": "LGA1700", "watts": 117},
    ],
    "motherboard": [
        {"id": "b550m", "name": "B550M micro-ATX (AM4 / DDR4)", "price": 99, "socket": "AM4", "ram_type": "DDR4", "form_factor": "mATX"},
        {"id": "b550_atx", "name": "B550 ATX (AM4 / DDR4)", "price": 135, "socket": "AM4", "ram_type": "DDR4", "form_factor": "ATX"},
        {"id": "b650m", "name": "B650M micro-ATX (AM5 / DDR5)", "price": 175, "socket": "AM5", "ram_type": "DDR5", "form_factor": "mATX"},
        {"id": "b660m", "name": "B660M micro-ATX (LGA1700 / DDR4)", "price": 130, "socket": "LGA1700", "ram_type": "DDR4", "form_factor": "mATX"},
    ],
    "ram": [
        {"id": "ddr4_16", "name": "16 GB DDR4 3200 MHz", "price": 48, "ram_type": "DDR4"},
        {"id": "ddr4_32", "name": "32 GB DDR4 3200 MHz", "price": 85, "ram_type": "DDR4"},
        {"id": "ddr5_16", "name": "16 GB DDR5 5600 MHz", "price": 72, "ram_type": "DDR5"},
        {"id": "ddr5_32", "name": "32 GB DDR5 5600 MHz", "price": 125, "ram_type": "DDR5"},
    ],
    "gpu": [
        {"id": "no_gpu", "name": "Sin GPU dedicada", "price": 0, "watts": 0},
        {"id": "rx_6600", "name": "AMD Radeon RX 6600", "price": 210, "watts": 132},
        # Modelos y precios ilustrativos. Consumo aproximado del GPU; puede variar por ensambladora.
        {"id": "rtx_3060_asus_dual", "name": "ASUS Dual GeForce RTX 3060 12 GB", "price": 250, "watts": 170},
        {"id": "rtx_3060_gigabyte", "name": "Gigabyte GeForce RTX 3060 Gaming OC 12 GB", "price": 270, "watts": 170},
        {"id": "rtx_3060ti_asus_rog", "name": "ASUS ROG Strix RTX 3060 Ti 8 GB", "price": 345, "watts": 200},
        {"id": "rtx_3060ti_gigabyte", "name": "Gigabyte Eagle GeForce RTX 3060 Ti 8 GB", "price": 310, "watts": 200},
        {"id": "rtx_4060", "name": "NVIDIA GeForce RTX 4060", "price": 315, "watts": 115},
        {"id": "rtx_4060_asus_dual", "name": "ASUS Dual GeForce RTX 4060 8 GB", "price": 330, "watts": 115},
        {"id": "rtx_4060_asus_rog", "name": "ASUS ROG Strix GeForce RTX 4060 8 GB", "price": 360, "watts": 115},
        {"id": "rtx_4060_gigabyte", "name": "Gigabyte WINDFORCE GeForce RTX 4060 8 GB", "price": 320, "watts": 115},
        {"id": "rtx_4060_aorus", "name": "Gigabyte AORUS RTX 4060 ELITE 8 GB", "price": 380, "watts": 115},
        {"id": "rtx_3070ti_evga", "name": "EVGA GeForce RTX 3070 Ti 8 GB", "price": 390, "watts": 290},
        {"id": "rtx_4070", "name": "NVIDIA GeForce RTX 4070", "price": 530, "watts": 200},
        {"id": "rtx_4070_super", "name": "NVIDIA GeForce RTX 4070 SUPER", "price": 620, "watts": 220},
    ],
    "storage": [
        {"id": "sata_512", "name": "SSD SATA 512 GB", "price": 44},
        {"id": "nvme_1tb", "name": "SSD NVMe 1 TB", "price": 76},
        {"id": "nvme_2tb", "name": "SSD NVMe 2 TB", "price": 129},
        {"id": "nvme_4tb", "name": "SSD NVMe 4 TB", "price": 250},
    ],
    "psu": [
        {"id": "psu_450", "name": "Fuente 450 W 80 Plus Bronze", "price": 48, "capacity": 450},
        {"id": "psu_550", "name": "Fuente 550 W 80 Plus Bronze", "price": 65, "capacity": 550},
        {"id": "psu_650", "name": "Fuente 650 W 80 Plus Bronze", "price": 88, "capacity": 650},
        {"id": "psu_750", "name": "Fuente 750 W 80 Plus Gold", "price": 124, "capacity": 750},
    ],
    "case": [
        {"id": "case_matx", "name": "Gabinete compacto micro-ATX", "price": 54, "supported": ("mATX",)},
        {"id": "case_atx", "name": "Gabinete ATX con ventilacion", "price": 88, "supported": ("ATX", "mATX")},
    ],
}

DEFAULT_SELECTION = {
    "cpu": "ryzen_5600",
    "motherboard": "b550m",
    "ram": "ddr4_16",
    "gpu": "rtx_4060",
    "storage": "nvme_1tb",
    "psu": "psu_650",
    "case": "case_matx",
}


def get_product(category, product_id):
    for product in CATALOG.get(category, ()):
        if product["id"] == product_id:
            return product
    raise ValueError(f"Componente desconocido: {category}={product_id}")
