"""Seleccion de producto. Una misma base de codigo genera BASIC o PREMIUM."""
import os

VARIANTS = {
    "BASIC": {
        "name": "Basica",
        "compatibility_check": False,
        "power_estimate": False,
        "pdf_export": False,
    },
    "PREMIUM": {
        "name": "Premium",
        "compatibility_check": True,
        "power_estimate": True,
        "pdf_export": True,
    },
}


def get_variant():
    value = os.environ.get("PCBUILDER_VARIANT", "BASIC").strip().upper()
    if value not in VARIANTS:
        raise ValueError("PCBUILDER_VARIANT debe ser BASIC o PREMIUM")
    return value


def get_features(variant=None):
    return VARIANTS[variant or get_variant()].copy()
