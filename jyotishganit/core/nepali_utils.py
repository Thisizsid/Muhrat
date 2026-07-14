"""
Nepali / Bikram Sambat utility functions for jyotishganit.

Provides:
- English → Nepali (Devanagari) planet name mapping
- AD (Gregorian) → BS (Bikram Sambat) date conversion
- Devanagari numeral formatting
- Age calculation with Devanagari output
"""

from datetime import datetime, date
from typing import Union

import nepali_datetime


# ── Planet Name Mappings ─────────────────────────────────────────────

PLANET_NAME_NEPALI = {
    "Ketu": "केतु",
    "Venus": "शुक्र",
    "Sun": "सूर्य",
    "Moon": "चन्द्र",
    "Mars": "मंगल",
    "Rahu": "राहु",
    "Jupiter": "गुरु",
    "Saturn": "शनि",
    "Mercury": "बुध",
}

# ── Tithi Name Mappings ──────────────────────────────────────────────

TITHI_NAME_NEPALI = {
    "Shukla Pratipada": "शुक्ल प्रतिपदा",
    "Shukla Dwitiya": "शुक्ल द्वितीया",
    "Shukla Tritiya": "शुक्ल तृतीया",
    "Shukla Chaturthi": "शुक्ल चतुर्थी",
    "Shukla Panchami": "शुक्ल पञ्चमी",
    "Shukla Shashthi": "शुक्ल षष्ठी",
    "Shukla Saptami": "शुक्ल सप्तमी",
    "Shukla Ashtami": "शुक्ल अष्टमी",
    "Shukla Navami": "शुक्ल नवमी",
    "Shukla Dashami": "शुक्ल दशमी",
    "Shukla Ekadashi": "शुक्ल एकादशी",
    "Shukla Dwadashi": "शुक्ल द्वादशी",
    "Shukla Trayodashi": "शुक्ल त्रयोदशी",
    "Shukla Chaturdashi": "शुक्ल चतुर्दशी",
    "Purnima": "पूर्णिमा",
    "Krishna Pratipada": "कृष्ण प्रतिपदा",
    "Krishna Dwitiya": "कृष्ण द्वितीया",
    "Krishna Tritiya": "कृष्ण तृतीया",
    "Krishna Chaturthi": "कृष्ण चतुर्थी",
    "Krishna Panchami": "कृष्ण पञ्चमी",
    "Krishna Shashthi": "कृष्ण षष्ठी",
    "Krishna Saptami": "कृष्ण सप्तमी",
    "Krishna Ashtami": "कृष्ण अष्टमी",
    "Krishna Navami": "कृष्ण नवमी",
    "Krishna Dashami": "कृष्ण दशमी",
    "Krishna Ekadashi": "कृष्ण एकादशी",
    "Krishna Dwadashi": "कृष्ण द्वादशी",
    "Krishna Trayodashi": "कृष्ण त्रयोदशी",
    "Krishna Chaturdashi": "कृष्ण चतुर्दशी",
    "Amavasya": "औंसी",
}

# ── Nakshatra Name Mappings ──────────────────────────────────────────

NAKSHATRA_NAME_NEPALI = {
    "Ashwini": "अश्विनी",
    "Bharani": "भरणी",
    "Krittika": "कृत्तिका",
    "Rohini": "रोहिणी",
    "Mrigashira": "मृगशिरा",
    "Ardra": "आर्द्रा",
    "Punarvasu": "पुनर्वसु",
    "Pushya": "पुष्य",
    "Ashlesha": "आश्लेषा",
    "Magha": "मघा",
    "Purva Phalguni": "पूर्वफाल्गुनी",
    "Uttara Phalguni": "उत्तरफाल्गुनी",
    "Hasta": "हस्ता",
    "Chitra": "चित्रा",
    "Swati": "स्वाती",
    "Vishakha": "विशाखा",
    "Anuradha": "अनुराधा",
    "Jyeshtha": "ज्येष्ठा",
    "Mula": "मूला",
    "Purva Ashadha": "पूर्वाषाढा",
    "Uttara Ashadha": "उत्तराषाढा",
    "Shravana": "श्रवण",
    "Dhanishta": "धनिष्ठा",
    "Shatabhisha": "शतभिषा",
    "Purva Bhadrapada": "पूर्वभाद्रपदा",
    "Uttara Bhadrapada": "उत्तरभाद्रपदा",
    "Revati": "रेवती",
}

# ── Yoga Name Mappings ───────────────────────────────────────────────

YOGA_NAME_NEPALI = {
    "Vishkambha": "विष्कम्भ",
    "Priti": "प्रीति",
    "Ayushman": "आयुष्मान्",
    "Saubhagya": "सौभाग्य",
    "Shobhana": "शोभन",
    "Atiganda": "अतिगण्ड",
    "Sukarma": "सुकर्मा",
    "Dhriti": "धृति",
    "Shula": "शूल",
    "Ganda": "गण्ड",
    "Vriddhi": "वृद्धि",
    "Dhruva": "ध्रुव",
    "Vyaghata": "व्याघात",
    "Harshana": "हर्षण",
    "Vajra": "वज्र",
    "Siddhi": "सिद्धि",
    "Vyatipata": "व्यतीपात",
    "Variyana": "वरीयान्",
    "Parigha": "परिघ",
    "Shiva": "शिव",
    "Siddha": "सिद्ध",
    "Sadhya": "साध्य",
    "Shubha": "शुभ",
    "Shukla": "शुक्ल",
    "Brahma": "ब्रह्म",
    "Indra": "इन्द्र",
    "Vaidhriti": "वैधृति",
}

# ── Karana Name Mappings ─────────────────────────────────────────────

KARANA_NAME_NEPALI = {
    "Bava": "बव",
    "Balava": "बालव",
    "Kaulava": "कौलव",
    "Taitila": "तैतिल",
    "Gara": "गर",
    "Vanija": "वणिज",
    "Vishti": "विष्टि",
    "Shakuni": "शकुनि",
    "Chatushpada": "चतुष्पाद",
    "Naga": "नाग",
    "Kimstughna": "किंस्तुघ्न",
}

# ── Vaara (Weekday) Name Mappings ────────────────────────────────────

VAARA_NAME_NEPALI = {
    "Sunday": "आइतवार",
    "Monday": "सोमवार",
    "Tuesday": "मंगलवार",
    "Wednesday": "बुधवार",
    "Thursday": "बिहीवार",
    "Friday": "शुक्रवार",
    "Saturday": "शनिवार",
}

# ── Devanagari Numeral Map ───────────────────────────────────────────

_DEVANAGARI_DIGITS = {
    "0": "०", "1": "१", "2": "२", "3": "३", "4": "४",
    "5": "५", "6": "६", "7": "७", "8": "८", "9": "९",
}


def to_devanagari_numeral(n: int) -> str:
    """Convert an integer to its Devanagari numeral string.

    >>> to_devanagari_numeral(26)
    '२६'
    >>> to_devanagari_numeral(0)
    '०'
    """
    return "".join(_DEVANAGARI_DIGITS[ch] for ch in str(n))


# ── AD → BS Date Conversion ─────────────────────────────────────────

# The nepali-datetime library supports BS years 1975–2100 (AD ~1918–2044).
# For dates outside this range we fall back to a linear approximation.
# The BS epoch offset is roughly 56 years, 8 months, 16 days ahead of AD.
_BS_EPOCH_OFFSET_DAYS = 20735  # ~56.75 years in days


def ad_to_bs(ad_date: Union[datetime, date]) -> str:
    """Convert an AD (Gregorian) date to a BS (Bikram Sambat) date string.

    Returns a string in ``YYYY-MM-DD`` format.

    Uses the ``nepali-datetime`` library when the date is within its
    supported range (BS 1975-2100, roughly AD 1918-2044).  Falls back
    to a linear approximation for dates outside that window.
    """
    if isinstance(ad_date, datetime):
        ad_date = ad_date.date()

    try:
        bs = nepali_datetime.date.from_datetime_date(ad_date)
        return f"{bs.year}-{bs.month:02d}-{bs.day:02d}"
    except (ValueError, OverflowError):
        # Fallback: approximate by shifting the AD date forward by ~56.75 years
        return _approximate_bs(ad_date)


def _approximate_bs(ad_date: date) -> str:
    """Rough AD → BS approximation for dates outside nepali-datetime range.

    The Bikram Sambat calendar is ~56 years 8½ months ahead of Gregorian.
    Month lengths differ in BS so this is approximate, but acceptable for
    far-future dasha projections.
    """
    # Use a reference point within the library's range to calibrate
    ref_ad = date(2000, 1, 1)
    try:
        ref_bs = nepali_datetime.date.from_datetime_date(ref_ad)
        ref_bs_tuple = (ref_bs.year, ref_bs.month, ref_bs.day)
    except (ValueError, OverflowError):
        # Ultimate fallback: hardcoded reference
        ref_bs_tuple = (2056, 9, 17)  # 2000-01-01 AD ≈ 2056-09-17 BS

    # Days between target and reference
    delta_days = (ad_date - ref_ad).days

    # Approximate BS year/month/day by simple offset
    approx_years = delta_days / 365.25
    bs_year = ref_bs_tuple[0] + int(approx_years)
    remaining_days = delta_days - int(approx_years) * 365
    # Approximate month (BS months average ~30.4 days)
    bs_month = ref_bs_tuple[1] + int(remaining_days / 30.4)
    bs_day = ref_bs_tuple[2] + int(remaining_days % 30.4)

    # Normalize month/day overflow
    while bs_day > 30:
        bs_day -= 30
        bs_month += 1
    while bs_month > 12:
        bs_month -= 12
        bs_year += 1

    return f"{bs_year}-{bs_month:02d}-{bs_day:02d}"


# ── Age Formatting ───────────────────────────────────────────────────

def calculate_age_nepali(birth_date: Union[datetime, date], target_date: Union[datetime, date]) -> str:
    """Calculate age in whole years between two dates and format in Devanagari.

    Returns a string like ``"२६ बर्ष"`` (26 years).
    """
    if isinstance(birth_date, datetime):
        birth_date = birth_date.date()
    if isinstance(target_date, datetime):
        target_date = target_date.date()

    age_years = target_date.year - birth_date.year
    # Adjust if birthday hasn't occurred yet in the target year
    if (target_date.month, target_date.day) < (birth_date.month, birth_date.day):
        age_years -= 1

    age_years = max(0, age_years)
    return f"{to_devanagari_numeral(age_years)} बर्ष"


def get_planet_name_nepali(english_name: str) -> str:
    """Get the Nepali (Devanagari) name for a planet.

    Falls back to the English name if no mapping exists.
    """
    return PLANET_NAME_NEPALI.get(english_name, english_name)


def get_tithi_name_nepali(english_name: str) -> str:
    """Get Devanagari name for a tithi. Falls back to English."""
    return TITHI_NAME_NEPALI.get(english_name, english_name)


def get_nakshatra_name_nepali(english_name: str) -> str:
    """Get Devanagari name for a nakshatra. Falls back to English."""
    return NAKSHATRA_NAME_NEPALI.get(english_name, english_name)


def get_yoga_name_nepali(english_name: str) -> str:
    """Get Devanagari name for a yoga. Falls back to English."""
    return YOGA_NAME_NEPALI.get(english_name, english_name)


def get_karana_name_nepali(english_name: str) -> str:
    """Get Devanagari name for a karana. Falls back to English."""
    return KARANA_NAME_NEPALI.get(english_name, english_name)


def get_vaara_name_nepali(english_name: str) -> str:
    """Get Devanagari name for a vaara (weekday). Falls back to English."""
    return VAARA_NAME_NEPALI.get(english_name, english_name)
