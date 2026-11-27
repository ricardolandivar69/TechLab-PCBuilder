"""Reglas puras de negocio. Se pueden probar sin ejecutar Django."""
from math import ceil
from .catalog import CATEGORIES, get_product


def estimate_power(cpu, gpu):
    """Estimacion didactica: CPU + GPU + 80 W de resto del sistema, 30% de margen.

    NO es una certificacion de seguridad electrica ni de compatibilidad real.
    """
    expected = cpu["watts"] + gpu["watts"] + 80
    suggested = ceil(expected * 1.30)
    return expected, suggested


def calculate_build(selection, premium=False):
    """Devuelve precio, componentes, advertencias y compatibilidad de la seleccion."""
    selected = {key: get_product(key, selection[key]) for key, _ in CATEGORIES}
    total = sum(item["price"] for item in selected.values())
    lines = [
        {"category": label, "name": selected[key]["name"], "price": selected[key]["price"]}
        for key, label in CATEGORIES
    ]
    cpu, motherboard, ram = (selected[k] for k in ("cpu", "motherboard", "ram"))
    gpu, psu, case = (selected[k] for k in ("gpu", "psu", "case"))
    expected, suggested = estimate_power(cpu, gpu)
    issues = []

    if premium:
        if cpu["socket"] != motherboard["socket"]:
            issues.append(
                f"Socket incompatible: CPU {cpu['socket']} y placa {motherboard['socket']}."
            )
        if ram["ram_type"] != motherboard["ram_type"]:
            issues.append(
                f"Memoria incompatible: RAM {ram['ram_type']} y placa {motherboard['ram_type']}."
            )
        if motherboard["form_factor"] not in case["supported"]:
            issues.append(
                f"Gabinete incompatible con placa {motherboard['form_factor']}."
            )
        if psu["capacity"] < suggested:
            issues.append(
                f"Fuente insuficiente: {psu['capacity']} W frente a la recomendacion estimada de {suggested} W."
            )
        if gpu["id"] == "no_gpu" and cpu["id"] in {"ryzen_5600", "i5_12400f"}:
            issues.append("La CPU seleccionada no ofrece graficos integrados en esta configuracion.")

    return {
        "lines": lines,
        "total": total,
        "issues": issues,
        "compatible": not issues,
        "expected_watts": expected,
        "suggested_psu_watts": suggested,
        "psu_capacity_watts": psu["capacity"],
    }
