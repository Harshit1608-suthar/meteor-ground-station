# METEOR Weather Satellite Ground Station

> A complete automated satellite ground station built using RTL-SDR V4  
>for receiving and decoding METEOR LRPT weather satellite imagery on 137 MHz.

**Student:** B.Tech ECE 3rd Year, PEC Chandigarh  
**Hardware:** RTL-SDR V4 · Antenna: V-dipole, 55 cm arms  
**Satellites:** Meteor M2-3 · Meteor M2-4 (137.900 MHz)
**Timeline:** July 2026 – Ongoing
**Location:** Chandigarh, Punjab — 30.73°N, 76.78°E

## Project Status

| Phase | Status |
|-------|--------|
| Phase 0 — Python Libraries | ✅ Complete |
| Phase 1 — Theory + Setup | 🔄 In Progress |
| Phase 2 — First Reception | ⏳ Pending |
| Phase 3 — Processing Pipeline | ⏳ Pending |
| Phase 4 — Automation | ⏳ Pending |
| Phase 5 — Documentation | ⏳ Pending |

---

## Gallery
*(Best received images will go here)*

---

## System Overview
Satellite → Antenna → RTL-SDR V4 → SatDump Decoder → Python Processing → Enhanced Image

---

## Software Dependencies

| Software | Purpose | Install |
|----------|---------|---------|
| Python 3.10+ | Image processing and automation | python.org |
| SatDump | Real-time satellite signal decoding | [satdump.org](https://www.satdump.org) |



## Results Summary
| Metric | Value |
|--------|-------|
| Total passes received | - |
| Satellites received | - |
| Best image elevation | - |
| Automated passes | - |

---

## Quick Start
```bash
pip install -r requirements.txt
python station/predict_passes.py
```

---

## Folder Guide
| Folder | Purpose |
|--------|---------|
| `station/` | Pass prediction, recording, automation |
| `processing/` | Image splitting, enhancement, pipeline |
| `gallery/` | Best decoded satellite images |
| `logs/` | Every pass logged with quality score |
| `notebooks/` | Elevation vs quality analysis |
| `docs/` | Full technical report |