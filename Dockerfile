# ── Stage 1: Build & download ephemeris data ─────────────────────────
FROM python:3.12-slim AS builder

WORKDIR /app

# Install build deps (needed for numpy/pandas wheels on some platforms)
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc g++ && \
    rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

# Pre-download ephemeris and star catalog so first request isn't slow
RUN python -c "\
from skyfield.api import Loader; \
loader = Loader('/astro-data', verbose=True); \
loader.timescale(); \
loader('de421.bsp'); \
print('Ephemeris downloaded successfully')"

RUN python -c "\
from skyfield.api import load; \
from skyfield.data import hipparcos; \
with load.open(hipparcos.URL) as f: \
    print(f'Hipparcos catalog downloaded: {f.name}')"


# ── Stage 2: Final slim image ────────────────────────────────────────
FROM python:3.12-slim

WORKDIR /app

# Copy installed Python packages from builder
COPY --from=builder /install /usr/local

# Copy pre-downloaded astronomical data
COPY --from=builder /astro-data /astro-data
# Hipparcos data goes to ~/.skyfield by default when using load.open()
COPY --from=builder /root/.skyfield /root/.skyfield

# Copy application source
COPY jyotishganit/ ./jyotishganit/
COPY setup.py pyproject.toml README.md ./

# Install the package itself (no deps, already installed)
RUN pip install --no-cache-dir --no-deps -e .

# Set the data directory so the app finds ephemeris without re-downloading
ENV JYOTISHGANIT_DATA_DIR=/astro-data

# Railway injects PORT env var; default to 8000 for local use
ENV PORT=8000

EXPOSE ${PORT}

# Use uvicorn with dynamic port binding
CMD uvicorn jyotishganit.api:app \
    --host 0.0.0.0 \
    --port ${PORT} \
    --workers 2 \
    --timeout-keep-alive 120
