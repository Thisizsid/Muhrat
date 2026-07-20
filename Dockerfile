# ── Stage 1: Build & download ephemeris data ─────────────────────────
FROM python:3.12-slim AS builder

WORKDIR /app

# Install build deps (needed for numpy/pandas wheels on some platforms)
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc g++ && \
    rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

# Make prefix-installed packages available for subsequent builder steps
ENV PYTHONPATH=/install/lib/python3.12/site-packages \
    PATH=/install/bin:$PATH

# Pre-download ephemeris and star catalog so first request isn't slow
RUN python -c "\
from skyfield.api import Loader; \
loader = Loader('/astro-data', verbose=True); \
loader.timescale(); \
loader('de421.bsp'); \
print('Ephemeris downloaded successfully')"

RUN python <<'EOF'
from skyfield.api import Loader
from skyfield.data import hipparcos
loader = Loader('/astro-data', verbose=True)
with loader.open(hipparcos.URL) as f:
    print(f'Hipparcos catalog downloaded: {f.name}')
EOF


# ── Stage 2: Final slim image ────────────────────────────────────────
FROM python:3.12-slim

WORKDIR /app

# Copy installed Python packages from builder
COPY --from=builder /install /usr/local

# Copy pre-downloaded astronomical data (ephemeris + hipparcos catalog)
COPY --from=builder /astro-data /astro-data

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

# Use uvicorn with dynamic port binding (JSON form for proper signal handling)
CMD ["sh", "-c", "uvicorn jyotishganit.api:app --host 0.0.0.0 --port ${PORT} --workers 2 --timeout-keep-alive 120"]
