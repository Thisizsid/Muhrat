"""
Ceremony-specific Muhurta (auspicious timing) rules for jyotishganit.

Each ceremony has preferred/avoided Tithis, Nakshatras, Yogas, and Vaaras
following classical Vedic Jyotish texts (Brihat Parashara Hora Shastra,
Muhurta Chintamani, Jataka Parijata).

A day is considered auspicious when ALL four criteria are satisfied.
"""

from typing import FrozenSet

# ── Tithi indices (1-based, 1=Shukla Pratipada … 15=Purnima, 16=Krishna Pratipada … 30=Amavasya)
# from jyotishganit.core.constants import TITHI_NAMES — use index+1


# ── Common sets shared across ceremonies ─────────────────────────────

_INAUSPICIOUS_YOGAS_COMMON: FrozenSet[str] = frozenset({
    "Vishkambha", "Atiganda", "Shula", "Ganda", "Vyaghata",
    "Vajra", "Vyatipata", "Parigha", "Vaidhriti",
})

_INAUSPICIOUS_TITHIS_COMMON: FrozenSet[int] = frozenset({4, 8, 9, 14, 30})  # Rikta + Amavasya

# ── Ceremony Rule Definitions ─────────────────────────────────────────

CEREMONY_RULES: dict = {

    # ── 1. अग्नि जुर्ने / विवाह (Marriage / Fire Ceremony) ────────────────────
    "agni_jurne": {
        "name_np": "अग्नि जुर्ने",
        "name_en": "Marriage (Agni Jurne)",
        "auspicious_tithis": frozenset({2, 3, 5, 6, 7, 10, 11, 12, 13, 15}),
        "auspicious_nakshatras": frozenset({
            "Rohini", "Mrigashira", "Magha", "Uttara Phalguni", "Hasta",
            "Swati", "Anuradha", "Uttara Ashadha", "Uttara Bhadrapada", "Revati",
        }),
        "avoid_yogas": _INAUSPICIOUS_YOGAS_COMMON,
        "auspicious_vaaras": frozenset({"Monday", "Wednesday", "Thursday", "Friday"}),
    },

    # ── 2. विवाह (Vivah — Wedding, separate from Agni Jurne) ──────────────────
    "vivah": {
        "name_np": "विवाह",
        "name_en": "Wedding (Vivah)",
        "auspicious_tithis": frozenset({2, 3, 5, 7, 10, 11, 12, 13}),
        "auspicious_nakshatras": frozenset({
            "Rohini", "Mrigashira", "Uttara Phalguni", "Hasta", "Swati",
            "Anuradha", "Uttara Ashadha", "Uttara Bhadrapada", "Revati",
        }),
        "avoid_yogas": _INAUSPICIOUS_YOGAS_COMMON,
        "auspicious_vaaras": frozenset({"Monday", "Wednesday", "Thursday", "Friday"}),
    },

    # ── 3. अन्नप्रासन (Annaprasan — First Rice Feeding) ───────────────────────
    "annaprasan": {
        "name_np": "अन्नप्रासन",
        "name_en": "Annaprasan (First Rice)",
        "auspicious_tithis": frozenset({2, 3, 5, 6, 7, 10, 11, 12, 13, 15}),
        "auspicious_nakshatras": frozenset({
            "Ashwini", "Rohini", "Mrigashira", "Punarvasu", "Pushya",
            "Hasta", "Chitra", "Swati", "Anuradha", "Shravana",
            "Dhanishta", "Uttara Phalguni", "Uttara Ashadha", "Uttara Bhadrapada", "Revati",
        }),
        "avoid_yogas": _INAUSPICIOUS_YOGAS_COMMON,
        "auspicious_vaaras": frozenset({"Sunday", "Monday", "Wednesday", "Thursday", "Friday"}),
    },

    # ── 4. घर सर्ने साइत / गृह प्रवेश (Griha Pravesh — House Entry) ──────────
    "griha_pravesh": {
        "name_np": "घर सर्ने साइत",
        "name_en": "Griha Pravesh (House Entry)",
        "auspicious_tithis": frozenset({2, 3, 5, 7, 10, 11, 12, 13, 15}),
        "auspicious_nakshatras": frozenset({
            "Rohini", "Mrigashira", "Uttara Phalguni", "Hasta", "Chitra",
            "Anuradha", "Uttara Ashadha", "Dhanishta", "Uttara Bhadrapada", "Revati",
            "Pushya",
        }),
        "avoid_yogas": _INAUSPICIOUS_YOGAS_COMMON,
        "auspicious_vaaras": frozenset({"Monday", "Wednesday", "Thursday", "Friday"}),
    },

    # ── 5. जग राख्ने साइत (Jag Rakhne — Foundation Laying) ───────────────────
    "jag_rakhne": {
        "name_np": "जग राख्ने साइत",
        "name_en": "Jag Rakhne (Foundation Laying)",
        "auspicious_tithis": frozenset({2, 3, 5, 7, 10, 11, 12, 13}),
        "auspicious_nakshatras": frozenset({
            "Rohini", "Mrigashira", "Hasta", "Uttara Phalguni",
            "Uttara Ashadha", "Uttara Bhadrapada", "Pushya", "Anuradha", "Revati",
        }),
        "avoid_yogas": _INAUSPICIOUS_YOGAS_COMMON,
        "auspicious_vaaras": frozenset({"Sunday", "Monday", "Wednesday", "Thursday", "Friday"}),
    },

    # ── 6. नामकरण (Namkaran — Naming Ceremony) ────────────────────────────────
    "namkaran": {
        "name_np": "नामकरण",
        "name_en": "Namkaran (Naming Ceremony)",
        "auspicious_tithis": frozenset({2, 3, 5, 6, 7, 10, 11, 12, 13, 15}),
        "auspicious_nakshatras": frozenset({
            "Ashwini", "Rohini", "Mrigashira", "Punarvasu", "Pushya",
            "Uttara Phalguni", "Hasta", "Chitra", "Swati", "Anuradha",
            "Shravana", "Dhanishta", "Uttara Bhadrapada", "Revati",
        }),
        "avoid_yogas": _INAUSPICIOUS_YOGAS_COMMON,
        "auspicious_vaaras": frozenset({"Sunday", "Monday", "Wednesday", "Thursday", "Friday"}),
    },

    # ── 7. व्रतबन्ध / बाह्रचोटी (Bratabandha — Sacred Thread Ceremony) ────────
    "bratabandha": {
        "name_np": "व्रतबन्ध",
        "name_en": "Bratabandha (Sacred Thread)",
        "auspicious_tithis": frozenset({2, 3, 5, 6, 7, 10, 11, 12, 13, 15}),
        "auspicious_nakshatras": frozenset({
            "Ashwini", "Rohini", "Mrigashira", "Punarvasu", "Pushya",
            "Hasta", "Chitra", "Swati", "Anuradha", "Uttara Phalguni",
            "Uttara Ashadha", "Shravana", "Uttara Bhadrapada", "Revati",
        }),
        "avoid_yogas": _INAUSPICIOUS_YOGAS_COMMON,
        "auspicious_vaaras": frozenset({"Sunday", "Monday", "Wednesday", "Thursday", "Friday"}),
    },
}

# ── Exported list of valid ceremony keys ─────────────────────────────

VALID_CEREMONIES: FrozenSet[str] = frozenset(CEREMONY_RULES.keys())

# ── Nepali month names ────────────────────────────────────────────────

NEPALI_MONTH_NAMES: dict = {
    1: "बैसाख",
    2: "जेठ",
    3: "असार",
    4: "साउन",
    5: "भदौ",
    6: "असोज",
    7: "कार्तिक",
    8: "मंसिर",
    9: "पुष",
    10: "माघ",
    11: "फागुन",
    12: "चैत",
}
