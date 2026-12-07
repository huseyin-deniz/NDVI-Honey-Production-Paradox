# NDVI–Honey Production Paradox: A Satellite-Based Assessment of Turkish Beekeeping Regions (2013–2024)

This research project investigates the paradoxical relationship between satellite-derived vegetation indices (**NDVI**) and honey production across major Turkish beekeeping regions. Combining **12 years of Sentinel-2 imagery** with **Turkish Statistical Institute (TÜİK)** honey production records (2013–2024), the study uncovers a **statistically significant negative correlation** between high NDVI values and honey yield, challenging the conventional *"greener is better"* assumption in remote-sensing-assisted apiculture.

---

## Key Findings

| Metric / Finding | Result |
| --- | --- |
| **Pearson Correlation** | `r = -0.637***` (`p < 0.001`) |
| **Spearman Rank Correlation** | `ρ = -0.719***` (`p < 0.001`) |
| **Sample Size** | `n = 48` (4 major beekeeping districts × 12 years) |
| **Study Regions** | Denizli (Buldan), Kırklareli (Lüleburgaz), Mersin (Erdemli), Mersin (Silifke) |
| **Regional Contrast** | **Erdemli:** `+207%` production growth in optimal NDVI range vs. **Kırklareli:** `+129%` enterprises, `-63%` production, `-84%` productivity |
| **Vegetation Trend** | All 4 districts show positive NDVI trends (`+1.0%` to `+3.4%`) |

### Visual Highlights

![Study Areas Performance Map](outputs/figures/turkey_study_areas_performance_map.png)

![Optimal NDVI Concept](outputs/figures/optimal_ndvi_concept.png)

> Full written analysis is available in [outputs/reports/comprehensive_analysis_report.md](outputs/reports/comprehensive_analysis_report.md).

---

## Repository Structure

```text
NDVI-Honey-Production-Paradox/
├── data/
│   ├── sentinenteldatasperyearforareas/   # District-level Sentinel-2 NDVI time series (2013–2024)
│   └── tuik copy/                         # TÜİK honey production statistics
├── sentinel/
│   └── sentinel_ndvi_analyzer.py          # Sentinel-2 NDVI temporal & class-area analysis
├── tuik/
│   └── tuik_production_analyzer.py        # TÜİK production & efficiency analysis
├── outputs/
│   ├── correlation/                       # Overall & regional correlation tables and heatmaps
│   ├── figures/                           # Publication-ready figures (300 DPI)
│   ├── reports/                           # Comprehensive markdown analysis report
│   ├── sentinel/                          # Processed NDVI summaries & temporal plots
│   └── tuik/                              # District-level production summaries & plots
└── requirements.txt
```

---

## Reproducing the Analysis

### Prerequisites
- Python `3.9+`

### Setup & Run
```bash
git clone https://github.com/huseyin-deniz/NDVI-Honey-Production-Paradox.git
cd NDVI-Honey-Production-Paradox

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Run Sentinel-2 NDVI analysis
python sentinel/sentinel_ndvi_analyzer.py

# Run TÜİK honey production analysis
python tuik/tuik_production_analyzer.py
```

---

## Data Sources

- **Sentinel-2 Level-2A:** ESA Copernicus satellite mission (2013–2024), processed via Google Earth Engine.
- **TÜİK:** Turkish Statistical Institute official apiculture and honey production records (2013–2024).

---

## Citation

If you reference this dataset, methodology, or findings in academic work, please cite:

```bibtex
@misc{deniz2025ndvihoneyparadox,
  author       = {Deniz, H{\"u}seyin},
  title        = {NDVI--Honey Production Paradox: A Satellite-Based Assessment of Turkish Beekeeping Regions (2013--2024)},
  year         = {2025},
  publisher    = {GitHub},
  howpublished = {\url{https://github.com/huseyin-deniz/NDVI-Honey-Production-Paradox}}
}
```

## Author & Contact

- **Hüseyin Deniz** — [huseyindeniz.me](https://huseyindeniz.me/) · [GitHub (@huseyin-deniz)](https://github.com/huseyin-deniz) · `huseyinn.dnz@gmail.com`
