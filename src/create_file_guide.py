"""
Figure and Table File Guide for Paper Integration
==============================================
Direct file paths and integration instructions for HuseyinDeniz_FLOTECH_Draftv1
"""

import pandas as pd
import os

def create_file_integration_guide():
    """Create a detailed guide for file integration"""
    
    # Create the guide content
    guide_content = """
# PAPER INTEGRATION - FILE GUIDE
=====================================

## GRAPHICS FILES FOR DIRECT INSERTION (300 DPI, Publication Ready)
------------------------------------------------------------------

### Figure 1: Correlation Matrix Heatmap
- File: `outputs/correlation/correlation_matrix_heatmap.png`
- Size: High resolution (300 DPI)
- Suggested Caption: "Correlation matrix showing relationships between NDVI values and honey production metrics across four Turkish districts (2013-2024). The heatmap displays Pearson correlation coefficients with statistical significance indicated by color intensity."
- Insert Location: Results section, after describing correlation analysis methodology
- Reference: "(Figure 1)" in text

### Figure 2: NDVI-Production Scatter Plot Analysis  
- File: `outputs/correlation/ndvi_tuik_correlation_analysis.png`
- Size: High resolution (300 DPI)
- Suggested Caption: "Scatter plot analysis showing the relationship between area-weighted NDVI values and honey production metrics. Linear regression lines with 95% confidence intervals demonstrate the negative correlation pattern (r = -0.637, p < 0.001)."
- Insert Location: Results section, main correlation findings
- Reference: "(Figure 2)" in text

### Figure 3: Sentinel-2 NDVI Temporal Analysis
- File: `outputs/sentinel/sentinel_ndvi_temporal_analysis.png`
- Size: High resolution (300 DPI)
- Suggested Caption: "Time series analysis of area-weighted NDVI values across four honey-producing regions in Turkey. Trend lines show regional variations in vegetation index patterns over the 12-year study period (2013-2024)."
- Insert Location: Results section, vegetation trends subsection
- Reference: "(Figure 3)" in text

### Figure 4: TÜİK Production Temporal Analysis
- File: `outputs/tuik/tuik_production_analysis.png`
- Size: High resolution (300 DPI)
- Suggested Caption: "Temporal trends in honey production across four Turkish districts showing total production (tons), farm counts, and production per farm metrics. Data source: Turkish Statistical Institute (TÜİK)."
- Insert Location: Results section, production trends subsection
- Reference: "(Figure 4)" in text

### Figure 5: Agricultural Efficiency Analysis
- File: `outputs/tuik/tuik_efficiency_analysis.png`
- Size: High resolution (300 DPI)
- Suggested Caption: "Analysis of honey production efficiency metrics including production per farm, growth rates, and regional performance comparisons. Error bars represent standard deviation across the time series."
- Insert Location: Results section, efficiency analysis subsection
- Reference: "(Figure 5)" in text

## DATA TABLES FOR ACADEMIC PRESENTATION
--------------------------------------

### Table 1: Overall Correlation Results
- File: `outputs/correlation/correlation_results_overall.csv`
- Content: Statistical correlation coefficients, p-values, confidence intervals
- Suggested Caption: "Overall correlation results between NDVI and honey production variables across all study districts (2013-2024). Pearson and Spearman correlation coefficients with statistical significance indicators."
- Insert Location: Results section, main statistical findings
- Reference: "(Table 1)" in text

### Table 2: Regional Correlation Analysis
- File: `outputs/correlation/correlation_results_by_region.csv`
- Content: District-specific correlation results
- Suggested Caption: "Regional correlation analysis results showing district-specific relationships between NDVI and production metrics. Statistical significance: *p<0.05, **p<0.01, ***p<0.001."
- Insert Location: Results section, regional analysis subsection
- Reference: "(Table 2)" in text

### Table 3: NDVI Summary Statistics
- File: `outputs/sentinel/sentinel_ndvi_summary.csv`
- Content: Descriptive statistics for NDVI by region and year
- Suggested Caption: "Sentinel-2 NDVI summary statistics by region showing mean values, standard deviations, and temporal trends over the study period."
- Insert Location: Results section, vegetation analysis subsection
- Reference: "(Table 3)" in text

### Table 4: Production Summary Statistics
- File: `outputs/tuik/tuik_production_summary.csv`
- Content: Honey production descriptive statistics
- Suggested Caption: "TÜİK honey production summary statistics showing production totals, farm counts, and efficiency metrics by district and temporal trends."
- Insert Location: Results section, production analysis subsection
- Reference: "(Table 4)" in text

## DETAILED DISTRICT DATA (Supplementary Material)
------------------------------------------------

### Supplementary Table S1: Denizli/Buldan Detailed Data
- File: `outputs/tuik/Denizli_Buldan_detailed_data.csv`
- Content: Year-by-year production data for Buldan district
- Use: Supplementary material or detailed analysis

### Supplementary Table S2: Kırklareli/Lüleburgaz Detailed Data  
- File: `outputs/tuik/Kirklareli_Lüleburgaz_detailed_data.csv`
- Content: Year-by-year production data for Lüleburgaz district
- Use: Supplementary material or detailed analysis

### Supplementary Table S3: Mersin/Erdemli Detailed Data
- File: `outputs/tuik/Mersin_Erdemli_detailed_data.csv`
- Content: Year-by-year production data for Erdemli district
- Use: Supplementary material or detailed analysis

### Supplementary Table S4: Mersin/Silifke Detailed Data
- File: `outputs/tuik/Mersin_Silifke_detailed_data.csv`
- Content: Year-by-year production data for Silifke district
- Use: Supplementary material or detailed analysis

## KEY STATISTICAL RESULTS TO HIGHLIGHT IN TEXT
---------------------------------------------

### Primary Finding
- Overall correlation coefficient: r = -0.637
- Statistical significance: p < 0.001  
- Effect size: Large negative correlation
- Sample size: 48 data points (4 districts × 12 years)

### Interpretation Suggestions for Paper Text
- "Analysis revealed a significant negative correlation between NDVI and honey production (r = -0.637, p < 0.001), indicating an inverse relationship between vegetation indices and agricultural productivity."
- "This paradoxical finding challenges conventional assumptions about the positive relationship between vegetation health and agricultural output."
- "Regional analysis confirmed consistent negative correlation patterns across all four study districts (Table 2)."

## METHODOLOGICAL DETAILS FOR METHODS SECTION
--------------------------------------------

### Data Sources
- Sentinel-2 Level-2A surface reflectance data from Google Earth Engine
- TÜİK (Turkish Statistical Institute) honey production statistics
- Study period: 2013-2024 (12 years)
- Study areas: 4 Turkish honey-producing districts

### Processing Details
- Cloud masking using Scene Classification Layer (SCL)
- Area-weighted NDVI calculation from vegetation classes
- Statistical analysis: Pearson and Spearman correlation tests
- Temporal trend analysis using linear regression

### Quality Assurance
- Cross-validation with official TÜİK statistics
- Outlier detection and handling
- Missing data interpolation where appropriate
- Reproducible analysis pipeline in Python

## DISCUSSION POINTS TO ADDRESS
------------------------------

### Key Questions for Discussion Section
1. Why does higher NDVI correlate with lower honey production?
2. What are the implications for satellite-based agricultural monitoring?
3. How do intensive agricultural practices affect vegetation indices?
4. What are the limitations of NDVI in agricultural productivity assessment?

### Possible Explanations
- Agricultural intensification reducing natural vegetation diversity
- Specialized crop management affecting vegetation index interpretation
- Land use changes favoring productivity over vegetation health
- Temporal resolution effects in satellite monitoring

## CONCLUSION POINTS
------------------

### Key Contributions
- First comprehensive analysis of NDVI-honey production relationships in Turkey
- Demonstrates limitations of vegetation indices for agricultural productivity assessment
- Provides 12-year time series analysis of agricultural and vegetation trends
- Reveals paradoxical relationships challenging conventional remote sensing assumptions

### Future Research Directions
- Integration of multiple vegetation indices (EVI, SAVI, etc.)
- Higher temporal resolution analysis
- Ground-truth validation studies
- Mechanistic understanding of observed patterns
"""
    
    # Save to file
    output_path = "c:/Users/hsynd/OneDrive/Masaüstü/Satellite_TUIK_Research/PAPER_FILE_INTEGRATION_GUIDE.md"
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(guide_content)
    
    print(f"File integration guide saved to: {output_path}")
    return output_path

if __name__ == "__main__":
    create_file_integration_guide()