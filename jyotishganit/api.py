"""
FastAPI application for jyotishganit Vedic astrology API.

Provides REST endpoints for Vedic astrological calculations.
"""

from datetime import datetime
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from jyotishganit.core.astronomical import (
    skyfield_time_from_datetime,
    calculate_ayanamsa,
)
from jyotishganit.components.panchanga import (
    create_panchanga,
    calculate_tithi_timing,
    calculate_nakshatra_timing,
    calculate_yoga_timing,
)
from jyotishganit.core.nepali_utils import (
    ad_to_bs,
    get_tithi_name_nepali,
    get_nakshatra_name_nepali,
    get_yoga_name_nepali,
    get_karana_name_nepali,
    get_vaara_name_nepali,
)
from jyotishganit.core.constants import TITHI_NAMES


# ── FastAPI App ──────────────────────────────────────────────────────

app = FastAPI(
    title="Jyotishganit API",
    description="High precision Vedic astrology calculations",
    version="0.1.0",
)


# ── Request / Response Models ────────────────────────────────────────




# ── Panchanga Request Model ──────────────────────────────────────────

class PanchangaRequest(BaseModel):
    """Request body for Panchanga / Muhurta calculation."""

    date: str = Field(
        ...,
        description="Date in YYYY-MM-DD format",
        examples=["2026-05-26"],
    )
    time: str = Field(
        ...,
        description="Time in HH:MM:SS format (24-hour)",
        examples=["10:30:00"],
    )
    latitude: float = Field(
        ...,
        description="Latitude in decimal degrees",
        examples=[27.7172],
    )
    longitude: float = Field(
        ...,
        description="Longitude in decimal degrees",
        examples=[85.3240],
    )
    timezone_offset: float = Field(
        default=5.75,
        description="UTC timezone offset in hours (e.g. 5.75 for Nepal)",
        examples=[5.75],
    )


# ── Panchanga Helper ─────────────────────────────────────────────────

def _fmt_time(dt_obj: datetime) -> str:
    """Format datetime to HH:MM string."""
    return dt_obj.strftime("%Y-%m-%d %H:%M")


def _build_panchanga_response(dt: datetime, tz: float):
    """Compute panchanga and return bilingual dict + ayanamsa value."""
    t = skyfield_time_from_datetime(dt, tz)
    ayanamsa = calculate_ayanamsa(t)
    panchanga = create_panchanga(dt, tz, ayanamsa)

    # Calculate timing for tithi, nakshatra, yoga
    tithi_timing = calculate_tithi_timing(dt, tz)
    nak_timing = calculate_nakshatra_timing(dt, tz, ayanamsa)
    yoga_timing = calculate_yoga_timing(dt, tz, ayanamsa)

    return {
        "tithi": {
            "en": panchanga.tithi,
            "np": get_tithi_name_nepali(panchanga.tithi),
            "start": _fmt_time(tithi_timing["start"]),
            "end": _fmt_time(tithi_timing["end"]),
        },
        "nakshatra": {
            "en": panchanga.nakshatra,
            "np": get_nakshatra_name_nepali(panchanga.nakshatra),
            "start": _fmt_time(nak_timing["start"]),
            "end": _fmt_time(nak_timing["end"]),
        },
        "yoga": {
            "en": panchanga.yoga,
            "np": get_yoga_name_nepali(panchanga.yoga),
            "start": _fmt_time(yoga_timing["start"]),
            "end": _fmt_time(yoga_timing["end"]),
        },
        "karana": {
            "en": panchanga.karana,
            "np": get_karana_name_nepali(panchanga.karana),
        },
        "vaara": {
            "en": panchanga.vaara,
            "np": get_vaara_name_nepali(panchanga.vaara),
        },
    }, ayanamsa


# ── Panchanga Endpoint ───────────────────────────────────────────────

@app.post("/api/v1/panchanga")
def panchanga(req: PanchangaRequest):
    """Calculate Panchanga (five Vedic limbs) for a given date/time/location.

    Returns Tithi, Nakshatra, Yoga, Karana, and Vaara in both
    English and Nepali (Devanagari) with Bikram Sambat date.
    """
    try:
        dt = datetime.strptime(f"{req.date} {req.time}", "%Y-%m-%d %H:%M:%S")
    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid date/time format: {e}. Use YYYY-MM-DD and HH:MM:SS.",
        )

    panchanga_data, ayanamsa = _build_panchanga_response(dt, req.timezone_offset)

    return {
        "panchanga": panchanga_data,
        "meta": {
            "date_ad": dt.strftime("%Y-%m-%d"),
            "time": dt.strftime("%H:%M:%S"),
            "date_bs": ad_to_bs(dt),
            "ayanamsa": round(ayanamsa, 4),
        },
    }


# ── Muhurta Scoring Constants ────────────────────────────────────────

# Tithi quality: index 1-30 mapped to quality
# Auspicious tithis: 2,3,5,7,10,11,12,13 (Shukla & Krishna)
# Inauspicious: 4,9,14,30(Amavasya),15(Purnima is neutral-good)
_AUSPICIOUS_TITHI_INDICES = {2, 3, 5, 7, 10, 11, 12, 13}
_INAUSPICIOUS_TITHI_INDICES = {4, 9, 14, 30}

# Inauspicious yogas (Vishkambha group)
_INAUSPICIOUS_YOGAS = {
    "Vishkambha", "Atiganda", "Shula", "Ganda", "Vyaghata",
    "Vajra", "Vyatipata", "Parigha", "Vaidhriti",
}

# Auspicious nakshatras for general muhurta
_AUSPICIOUS_NAKSHATRAS = {
    "Ashwini", "Rohini", "Mrigashira", "Punarvasu", "Pushya",
    "Hasta", "Chitra", "Swati", "Anuradha", "Shravana",
    "Dhanishta", "Revati", "Uttara Phalguni", "Uttara Ashadha",
    "Uttara Bhadrapada",
}
_INAUSPICIOUS_NAKSHATRAS = {
    "Bharani", "Ardra", "Ashlesha", "Magha", "Jyeshtha",
    "Mula", "Purva Phalguni", "Purva Ashadha", "Purva Bhadrapada",
}


def _get_tithi_index(tithi_name: str) -> int:
    """Get 1-based tithi index from name."""
    from jyotishganit.core.constants import TITHI_NAMES
    try:
        return TITHI_NAMES.index(tithi_name) + 1
    except ValueError:
        return 0


def _score_muhurta(panchanga_data: dict) -> dict:
    """Score auspiciousness of the moment based on Panchanga elements."""
    score = 0
    details = {}

    # 1. Tithi quality
    tithi_en = panchanga_data["tithi"]["en"]
    tithi_idx = _get_tithi_index(tithi_en)
    if tithi_idx in _AUSPICIOUS_TITHI_INDICES:
        details["tithi_quality"] = "auspicious"
        score += 1
    elif tithi_idx in _INAUSPICIOUS_TITHI_INDICES:
        details["tithi_quality"] = "inauspicious"
        score -= 1
    else:
        details["tithi_quality"] = "neutral"

    # 2. Nakshatra quality
    nak_en = panchanga_data["nakshatra"]["en"]
    if nak_en in _AUSPICIOUS_NAKSHATRAS:
        details["nakshatra_quality"] = "auspicious"
        score += 1
    elif nak_en in _INAUSPICIOUS_NAKSHATRAS:
        details["nakshatra_quality"] = "inauspicious"
        score -= 1
    else:
        details["nakshatra_quality"] = "neutral"

    # 3. Yoga quality
    yoga_en = panchanga_data["yoga"]["en"]
    if yoga_en in _INAUSPICIOUS_YOGAS:
        details["yoga_quality"] = "inauspicious"
        score -= 1
    else:
        details["yoga_quality"] = "auspicious"
        score += 1

    # 4. Vaara quality
    vaara_en = panchanga_data["vaara"]["en"]
    auspicious_days = {"Monday", "Wednesday", "Thursday", "Friday"}
    if vaara_en in auspicious_days:
        details["vaara_quality"] = "auspicious"
        score += 1
    elif vaara_en in {"Tuesday", "Saturday"}:
        details["vaara_quality"] = "inauspicious"
        score -= 1
    else:
        details["vaara_quality"] = "neutral"

    # Overall verdict
    if score >= 2:
        details["overall"] = "auspicious"
        details["recommendation"] = "शुभ मुहूर्त — यो समय शुभ कार्यका लागि उपयुक्त छ।"
    elif score <= -1:
        details["overall"] = "inauspicious"
        details["recommendation"] = "अशुभ मुहूर्त — यो समयमा शुभ कार्य नगर्नु उचित हुन्छ।"
    else:
        details["overall"] = "neutral"
        details["recommendation"] = "सामान्य मुहूर्त — विशेष शुभ वा अशुभ छैन।"

    details["score"] = score
    return details


# ── Muhurta Endpoint ─────────────────────────────────────────────────

@app.post("/api/v1/muhurta")
def muhurta(req: PanchangaRequest):
    """Evaluate Muhurta (auspiciousness) for a given date/time/location.

    Scores each Panchanga element and returns an overall recommendation
    in both English and Nepali.
    """
    try:
        dt = datetime.strptime(f"{req.date} {req.time}", "%Y-%m-%d %H:%M:%S")
    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid date/time format: {e}. Use YYYY-MM-DD and HH:MM:SS.",
        )

    panchanga_data, ayanamsa = _build_panchanga_response(dt, req.timezone_offset)
    muhurta_result = _score_muhurta(panchanga_data)

    return {
        "panchanga": panchanga_data,
        "muhurta": muhurta_result,
        "meta": {
            "date_ad": dt.strftime("%Y-%m-%d"),
            "time": dt.strftime("%H:%M:%S"),
            "date_bs": ad_to_bs(dt),
            "ayanamsa": round(ayanamsa, 4),
        },
    }



