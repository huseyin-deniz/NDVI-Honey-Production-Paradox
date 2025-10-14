#!/usr/bin/env python3
"""
Precision Beekeeping Framework Creator
=====================================
SLAYT 6 için precision beekeeping framework görseli oluştur
"""

import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

def create_precision_beekeeping_framework():
    """Precision beekeeping framework diyagramı"""
    
    print("🎨 Precision beekeeping framework oluşturuluyor...")
    
    fig, ax = plt.subplots(1, 1, figsize=(14, 10))
    
    # Framework components
    components = [
        # Input layer (Data Sources)
        {'text': 'Satellite\nData\n(NDVI)', 'xy': (2, 8), 'color': '#3498DB', 'size': (1.2, 0.8)},
        {'text': 'Weather\nData', 'xy': (5, 8), 'color': '#E74C3C', 'size': (1.2, 0.8)},
        {'text': 'TÜİK\nStatistics', 'xy': (8, 8), 'color': '#F39C12', 'size': (1.2, 0.8)},
        {'text': 'Field\nObservations', 'xy': (11, 8), 'color': '#27AE60', 'size': (1.2, 0.8)},
        
        # Processing layer  
        {'text': 'AI/ML\nProcessing\nEngine', 'xy': (6.5, 6), 'color': '#9B59B6', 'size': (2.0, 1.0)},
        
        # Analysis layer
        {'text': 'Optimal NDVI\nThresholds\n(0.3-0.6)', 'xy': (2, 4), 'color': '#27AE60', 'size': (1.5, 1.0)},
        {'text': 'Flowering\nCalendars\nTiming', 'xy': (5, 4), 'color': '#E67E22', 'size': (1.5, 1.0)},
        {'text': 'Monoculture\nRisk\nAssessment', 'xy': (8, 4), 'color': '#E74C3C', 'size': (1.5, 1.0)},
        {'text': 'Access\nFeasibility\nMapping', 'xy': (11, 4), 'color': '#3498DB', 'size': (1.5, 1.0)},
        
        # Output layer
        {'text': 'Location\nRecommendations', 'xy': (3.5, 2), 'color': '#2ECC71', 'size': (1.5, 1.0)},
        {'text': 'Productivity\nPredictions', 'xy': (6.5, 2), 'color': '#3498DB', 'size': (1.5, 1.0)},
        {'text': 'Risk\nWarnings', 'xy': (9.5, 2), 'color': '#E74C3C', 'size': (1.5, 1.0)},
        
        # End user
        {'text': 'PRECISION\nBEEKEEPER\n🐝', 'xy': (6.5, 0.5), 'color': '#8E44AD', 'size': (2.5, 1.0)}
    ]
    
    # Draw components
    for comp in components:
        if 'PRECISION' in comp['text']:
            # Special styling for end user
            rect = plt.Rectangle((comp['xy'][0]-comp['size'][0]/2, comp['xy'][1]-comp['size'][1]/2), 
                               comp['size'][0], comp['size'][1],
                               facecolor=comp['color'], alpha=0.9, edgecolor='black', linewidth=4)
        else:
            rect = plt.Rectangle((comp['xy'][0]-comp['size'][0]/2, comp['xy'][1]-comp['size'][1]/2), 
                               comp['size'][0], comp['size'][1],
                               facecolor=comp['color'], alpha=0.8, edgecolor='black', linewidth=2)
        ax.add_patch(rect)
        
        ax.text(comp['xy'][0], comp['xy'][1], comp['text'], 
               ha='center', va='center', fontweight='bold', 
               fontsize=9 if 'PRECISION' not in comp['text'] else 14,
               color='white')
    
    # Arrows showing data flow
    arrows = [
        # Inputs to processing
        ((2, 7.6), (5.5, 6.5)),
        ((5, 7.6), (6.5, 6.5)),  
        ((8, 7.6), (7.5, 6.5)),
        ((11, 7.6), (7.5, 6.5)),
        
        # Processing to analysis
        ((5.5, 5.5), (2.75, 4.5)),
        ((6.5, 5.5), (5, 4.5)),
        ((7.5, 5.5), (8, 4.5)),
        ((7.5, 5.5), (11, 4.5)),
        
        # Analysis to outputs
        ((2.75, 3.5), (3.5, 2.5)),
        ((6.25, 3.5), (6.5, 2.5)),
        ((9.25, 3.5), (9.5, 2.5)),
        
        # Outputs to end user
        ((3.5, 1.5), (5.75, 1)),
        ((6.5, 1.5), (6.5, 1)),
        ((9.5, 1.5), (7.25, 1))
    ]
    
    for start, end in arrows:
        ax.annotate('', xy=end, xytext=start,
                   arrowprops=dict(arrowstyle='->', lw=2, color='darkblue'))
    
    # Add key findings as text boxes
    key_findings = [
        {'text': 'KEY FINDING:\nr = -0.637***', 'xy': (1, 6.5), 'color': 'red'},
        {'text': 'OPTIMAL NDVI:\n0.3 - 0.6 range', 'xy': (12, 6.5), 'color': 'green'},
        {'text': 'SUCCESS STORY:\nErdemli +220.8%', 'xy': (1, 1.5), 'color': 'green'},
        {'text': 'FAILURE CASE:\nKırklareli -58.6%', 'xy': (12, 1.5), 'color': 'red'}
    ]
    
    for finding in key_findings:
        ax.text(finding['xy'][0], finding['xy'][1], finding['text'], 
               ha='center', va='center', fontweight='bold', fontsize=10,
               bbox=dict(boxstyle='round,pad=0.5', facecolor=finding['color'], alpha=0.7, edgecolor='black'))
    
    # Title and labels
    ax.set_xlim(0, 13)
    ax.set_ylim(-0.5, 9.5)
    ax.set_title('Precision Beekeeping Framework\nData-Driven Arıcılık Ekosistemi', 
                fontsize=18, fontweight='bold', pad=20)
    ax.axis('off')
    
    # Add layer labels
    layer_labels = [
        {'text': 'DATA SOURCES', 'xy': (6.5, 8.8), 'color': 'darkblue'},
        {'text': 'AI PROCESSING', 'xy': (6.5, 6.8), 'color': 'purple'},
        {'text': 'ANALYSIS TOOLS', 'xy': (6.5, 4.8), 'color': 'darkgreen'},
        {'text': 'ACTIONABLE OUTPUTS', 'xy': (6.5, 2.8), 'color': 'darkorange'},
        {'text': 'END USER', 'xy': (6.5, 1.3), 'color': 'darkred'}
    ]
    
    for label in layer_labels:
        ax.text(label['xy'][0], label['xy'][1], label['text'], 
               ha='center', va='center', fontweight='bold', fontsize=12,
               color=label['color'], style='italic')
    
    # Add workflow arrows on sides
    ax.annotate('', xy=(0.2, 1), xytext=(0.2, 8),
               arrowprops=dict(arrowstyle='->', lw=4, color='darkgreen'))
    ax.text(0.1, 4.5, 'WORKFLOW', rotation=90, ha='center', va='center', 
           fontweight='bold', fontsize=14, color='darkgreen')
    
    plt.tight_layout()
    plt.savefig('outputs/figures/precision_beekeeping_framework.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    print("✅ Precision beekeeping framework oluşturuldu")

def main():
    """Ana fonksiyon"""
    
    print("🚀 Precision beekeeping framework görseli oluşturuluyor...")
    
    # Output directory oluştur
    Path("outputs/figures").mkdir(parents=True, exist_ok=True)
    
    # Framework görselini oluştur
    create_precision_beekeeping_framework()
    
    print("\n🎉 PRECISION BEEKEEPING FRAMEWORK HAZIR!")
    print("📁 Oluşturulan dosya:")
    print("   - precision_beekeeping_framework.png")
    print("\n🎨 SLAYT 6 için görsel hazır!")

if __name__ == "__main__":
    main()