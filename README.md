# NDVI-Honey Production Paradox: A Satellite-Based Assessment of Turkish Beekeeping Regions (2013-2024)

## Project Overview
This research project investigates the paradoxical relationship between satellite-derived vegetation indices (NDVI) and honey production in Turkish beekeeping regions. Using 12 years of Sentinel-2 imagery and Turkish Statistical Institute (TÜİK) honey production records, the study reveals a **strong negative correlation (r = -0.637, p < 0.001)** between high NDVI values and honey production, challenging conventional remote sensing assumptions in apiculture.

## Research Objectives  
1. **NDVI-Production Paradox Investigation**: Analyze unexpected negative correlation between vegetation health and honey yields
2. **Multi-District Analysis**: Compare 4 major honey-producing districts (Denizli/Buldan, Kırklareli/Lüleburgaz, Mersin/Erdemli, Mersin/Silifke)
3. **Precision Beekeeping Framework**: Develop optimal vegetation thresholds rather than maximum greenness paradigm
4. **Statistical Validation**: Employ both Pearson and Spearman correlation analysis with 48 data points
5. **Scientific Publication**: FLOTECH-HONEY 2025 conference proceedings and peer-review submission

## Methodology
- **Satellite Data**: Sentinel-2 Level-2A NDVI processing via Google Earth Engine
- **Agricultural Statistics**: TÜİK honey production data (2013-2024) across Turkish provinces  
- **Statistical Analysis**: Pearson correlation, linear regression, significance testing
- **Visualization**: Publication-quality plots, temporal trends, correlation matrices

## Key Findings (Published Results)
- **🚨 PARADOX DISCOVERED**: Strong negative correlation between NDVI and honey production
  - **Pearson r = -0.637*** (p < 0.001)
  - **Spearman ρ = -0.719*** (p < 0.001)
- **📊 Statistical Power**: 48 data points (4 districts × 12 years) with robust significance
- **🎯 Regional Contrasts**: 
  - **Erdemli SUCCESS**: +207% production increase (optimal NDVI range)
  - **Kırklareli PARADOX**: +129% enterprises, -63% production, -84% productivity
- **🌱 NDVI Trends**: All regions show positive vegetation trends (1.0-3.4% increase)
- **🔬 Precision Beekeeping**: New paradigm emphasizing optimal vs. maximum vegetation thresholds

## Technology Stack
- **Python 3.9+**: Primary analysis environment
- **Google Earth Engine**: Satellite data processing platform
- **Pandas/NumPy**: Data manipulation and statistical analysis
- **Matplotlib/Seaborn**: Scientific visualization and plotting
- **Jupyter Notebooks**: Interactive analysis and documentation
- **GDAL/Rasterio**: Geospatial data processing (optional)

## Project Structure (Paper-Aligned Organization)
```
├── 📄 PAPER.MD                           # Main research paper
├── 📄 PRESENTATION_SPEECH_SCRIPT.md      # FLOTECH-HONEY 2025 presentation
├── 📁 data/
│   ├── sentinenteldatasperyearforareas/  # District-specific NDVI time series
│   ├── tuik copy/                        # TÜİK honey production statistics
│   └── processed/                        # Merged analysis datasets
├── 📁 src/                               # Analysis codebase (paper-verified)
│   ├── 🔬 analysis/                      # Statistical analysis & verification
│   │   ├── paper_verification_analysis.py  # r=-0.637 validation
│   │   ├── run_complete_analysis.py         # Main analysis pipeline
│   │   └── verify_paper_findings.py         # Results verification
│   ├── 📈 correlation/                   # Correlation analysis
│   │   ├── correlation_analysis.py          # Pearson & Spearman analysis
│   │   └── create_spearman_improved.py      # ρ=-0.719 analysis
│   ├── 🎨 visualization/                 # Figure generation (Figure 1-5)
│   │   ├── create_intensive_visuals.py      # Publication-quality plots
│   │   ├── create_regression_plots_v2.py    # Regression analysis plots
│   │   ├── create_simple_heatmaps.py        # Correlation matrices
│   │   └── create_precision_framework.py    # Framework diagram
│   └── 🔄 data_processing/              # Document & data processing
├── 📁 outputs/                          # Generated results
│   ├── figures/                         # Publication figures (300 DPI)
│   ├── tables/                          # Statistical results
│   └── correlation/                     # Correlation analysis outputs
└── 📁 paper/                            # Paper-related documents
├── outputs/
│   ├── figures/           # Publication-ready plots
│   ├── tables/           # Statistical results tables
│   └── reports/          # Generated analysis reports
├── paper/
│   ├── manuscript.md     # Research article draft
│   ├── references.bib    # Bibliography
│   └── supplementary/    # Additional materials
└── requirements.txt      # Python dependencies
```

## Getting Started
1. **Environment Setup**: Install Python dependencies via `pip install -r requirements.txt`
2. **Data Access**: Configure Google Earth Engine API access for satellite data
3. **TÜİK Data**: Load official honey production statistics into `/data/tuik/`
4. **Analysis**: Run Jupyter notebooks in sequence for complete analysis workflow
5. **Results**: Generate publication outputs in `/outputs/` and `/paper/` directories

## Data Sources
- **Sentinel-2**: ESA Copernicus satellite mission (2013-2024)
- **TÜİK**: Turkish Statistical Institute agricultural production data
- **Study Regions**: Mersin, Denizli, Kırklareli provinces
- **Temporal Coverage**: 12-year analysis period with annual statistics

## Expected Outcomes
- Peer-reviewed research publication
- Statistical validation of satellite monitoring for agriculture
- Regional vegetation performance assessment framework
- Integration methodology for multi-source agricultural data
- Open-source analysis tools for similar research applications

## Contact & Collaboration
This research supports sustainable agriculture monitoring and precision farming applications across Turkey and similar Mediterranean agricultural systems.