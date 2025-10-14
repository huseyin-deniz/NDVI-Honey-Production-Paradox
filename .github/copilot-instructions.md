# Satellite Remote Sensing & TÜİK Agricultural Statistics Integration Research

## Essential Knowledge for AI Coding Agents

### Project Purpose & Data Architecture
Analyzes vegetation-productivity relationships using Sentinel-2 NDVI time series (2013-2024) and TÜİK honey production statistics across Turkish agricultural districts. Main workflow: GEE data processing → statistical correlation → publication outputs.

### Critical Data Structure & File Patterns
- **Sentinel-2 NDVI Data:** `/data/sentinenteldatasperyearforareas/`
  - Pattern: `{District}_{Crop}_NDVIclassArea_{Month}_{YearRange}.csv`
  - Example: `Buldan_kekik_NDVIclassArea_June_2013_2024.csv`
  - Contains: NDVI area classes (10m², 20m², 30m², 40m²) by year with cloud filtering (SCL)
  - Key districts: Buldan (kekik/thyme), Erdemli (narenciye/citrus), Kırklareli-Lüleburgaz (ayçiçeği/sunflower), Silifke

- **TÜİK Agricultural Data:** `/data/tuik copy/tuikdataset.csv`
  - Columns: Year, District, Farm_count, Production_ton, Production_per_farm
  - District format: "Province/District" (e.g., "Denizli/Buldan", "Kırklareli/Lüleburgaz")
  - Time series: 2013-2024 honey production statistics

### Data Processing Workflow
1. **NDVI Processing:** Load district-specific CSV files, extract area-weighted NDVI means from class distributions
2. **TÜİK Integration:** Match district names between datasets, align temporal coverage
3. **Statistical Analysis:** Pearson/Spearman correlations, scatter plots, trend analysis
4. **Output Generation:** Publication-ready figures, correlation matrices, trend graphs

### Project-Specific Conventions
- **District Matching:** Handle name variations (Lüleburgaz vs L�leburgaz encoding issues)
- **NDVI Calculation:** Use area-weighted averages: `sum(area_class * class_value) / total_area`
- **Temporal Analysis:** Focus on May-July growing season for vegetation indices
- **Statistical Methods:** Use both Pearson (linear) and Spearman (monotonic) correlations

### Key Analysis Components
- **Correlation Analysis:** NDVI vs Production_ton, NDVI vs Production_per_farm, NDVI vs Farm_count
- **Trend Analysis:** 12-year temporal trends for both NDVI and production metrics
- **Regional Comparison:** Cross-district performance assessment
- **Seasonal Focus:** May-July NDVI for agricultural productivity correlation

### File Organization & Outputs
- `/data/processed/`: Merged NDVI-TÜİK datasets for analysis
- `/outputs/figures/`: Scatter plots, correlation matrices, trend graphs
- `/outputs/tables/`: Statistical results (correlation coefficients, p-values)
- `/notebooks/`: Sequential analysis workflow (01_data_exploration → 04_correlation_analysis)

### Technical Dependencies
- **Google Earth Engine:** Source of cloud-filtered Sentinel-2 NDVI data
- **Statistical Libraries:** Focus on scipy.stats, pingouin for correlation analysis
- **Visualization:** Matplotlib/Seaborn for publication-quality scientific plots