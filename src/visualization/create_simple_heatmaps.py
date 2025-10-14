#!/usr/bin/env python3
"""
SIMPLE CORRELATION HEATMAPS - PEARSON & SPEARMAN
===============================================
Just recreate the two side-by-side heatmaps, clean and simple
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

def create_simple_correlation_heatmaps():
    """Create simple side-by-side Pearson and Spearman correlation heatmaps"""
    
    print("🎨 Creating simple correlation heatmaps...")
    
    # Variables for the correlation matrix
    variables = ['Production\n(tons)', 'Farm\nCount', 'Production\nper Farm\n(tons)']
    row_variables = ['Weighted\nAvg\nNDVI', 'High\nNDVI\nRatio\n(%)', 'Total\nArea\n(ha)']
    
    # Correlation matrices from actual data
    pearson_matrix = np.array([
        [-0.228, -0.288, -0.044],  # Weighted Avg NDVI
        [-0.637, -0.560, -0.237],  # High NDVI Ratio (%)
        [0.478, 0.795, -0.238]     # Total Area (ha)
    ])
    
    spearman_matrix = np.array([
        [-0.297, -0.243, -0.047],  # Weighted Avg NDVI
        [-0.719, -0.588, -0.347],  # High NDVI Ratio (%)
        [0.485, 0.669, -0.387]     # Total Area (ha)
    ])
    
    # Create figure with two subplots
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
    
    # Pearson correlation heatmap
    sns.heatmap(pearson_matrix, 
                annot=True, 
                cmap='RdBu_r', 
                center=0,
                xticklabels=variables, 
                yticklabels=row_variables,
                square=True, 
                fmt='.3f', 
                cbar_kws={"shrink": .8},
                annot_kws={'fontsize': 12, 'fontweight': 'bold'},
                ax=ax1)
    
    ax1.set_title('Pearson Correlation', fontsize=14, fontweight='bold', pad=20)
    
    # Spearman correlation heatmap
    sns.heatmap(spearman_matrix, 
                annot=True, 
                cmap='RdBu_r', 
                center=0,
                xticklabels=variables, 
                yticklabels=row_variables,
                square=True, 
                fmt='.3f', 
                cbar_kws={"shrink": .8},
                annot_kws={'fontsize': 12, 'fontweight': 'bold'},
                ax=ax2)
    
    ax2.set_title('Spearman Correlation', fontsize=14, fontweight='bold', pad=20)
    
    # Main title
    plt.suptitle('Correlation Matrix: NDVI vs Honey Production Metrics', 
                 fontsize=16, fontweight='bold', y=0.98)
    
    plt.tight_layout()
    plt.savefig('outputs/figures/correlation_heatmaps_simple.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    print("✅ Simple correlation heatmaps created!")

def main():
    """Main execution function"""
    
    print("🚀 CREATING SIMPLE CORRELATION HEATMAPS")
    print("=" * 45)
    
    create_simple_correlation_heatmaps()
    
    print("\n🎉 SIMPLE HEATMAPS COMPLETED!")
    print("📁 Generated file:")
    print("   - correlation_heatmaps_simple.png")
    print("\n✅ CLEAN AND SIMPLE - NO EXTRA DETAILS!")

if __name__ == "__main__":
    main()