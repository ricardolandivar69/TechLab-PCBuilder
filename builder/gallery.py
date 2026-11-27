"""Galeria de videos oficiales TechLab.ec.

Las tres tarjetas apuntan a publicaciones exactas proporcionadas por el usuario.
Las miniaturas corresponden a las capturas que aporto el usuario,
reel-1.png, reel-2.png y reel-3.png en ese orden. Los enlaces
individuales apuntan a las tres publicaciones de TechLab.ec.
"""
from pathlib import Path

POSTS = (
    ("https://www.instagram.com/p/DFvv3eFxn2J/", "Video 01 · TechLab.ec"),
    ("https://www.instagram.com/p/DE0DW2qx94a/", "Video 02 · TechLab.ec"),
    ("https://www.instagram.com/p/C0SRtJFrUu3/", "Video 03 · TechLab.ec"),
)

HARDWARE = (
    ("build-refrigeracion.png", "Ensamblajes personalizados", "Ensamblaje de computadora con refrigeración líquida"),
    ("build-tarjeta-grafica.png", "Tarjetas gráficas de alta gama", "Tarjeta gráfica ROG Strix de tres ventiladores"),
    ("build-personalizada.png", "Equipos de alta gama", "PC personalizada con refrigeración líquida TechLab"),
)


def get_gallery():
    static_dir = Path(__file__).resolve().parent / "static" / "builder"
    result = []
    for i, (link, title) in enumerate(POSTS, 1):
        thumbnail = None
        for ext in ("jpg", "jpeg", "png", "webp"):
            filename = f"reel-{i}.{ext}"
            if (static_dir / filename).is_file():
                thumbnail = f"builder/{filename}"
                break
        result.append({
            "id": i,
            "title": title,
            "alt": f"Portada original del video {i} de TechLab.ec",
            "image": thumbnail,
            "link": link,
            "direct_reel": True,
            "link_label": "Ver publicación original",
        })
    return result


def get_hardware():
    return [
        {"image": f"builder/{image}", "title": title, "alt": alt}
        for image, title, alt in HARDWARE
    ]
