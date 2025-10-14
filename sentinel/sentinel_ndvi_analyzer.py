#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Sentinel-2 NDVI Temporal Analysis (2013-2024)
============================================
Zaman serisi analizi ve trend değerlendirmesi için Sentinel NDVI verilerini işler
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
import warnings
warnings.filterwarnings('ignore')

plt.switch_backend('Agg')
plt.rcParams['font.size'] = 10
plt.rcParams['axes.titlesize'] = 12

class SentinelNDVIAnalyzer:
    
    def __init__(self, data_dir="../data/sentinenteldatasperyearforareas", output_dir="../outputs/sentinel"):
        self.data_dir = Path(data_dir)
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        # Dosya bilgileri
        self.files = {
            'Buldan_Kekik': 'Buldan_kekik_NDVIclassArea_June_2013_2024.csv',
            'Erdemli_Narenciye': 'Erdemli_narenciye_NDVIclassArea_2013_2024.csv', 
            'Kirklareli_Aycicegi': 'Kirklareli_Luleburgaz_aycicegi_NDVIclassArea_2013_2024.csv',
            'Silifke': 'Silifke_NDVIclassArea_2013_2024.csv'
        }
        
    def load_and_process_data(self):
        """Tüm bölge verilerini yükle ve işle"""
        all_data = {}
        
        for region, filename in self.files.items():
            file_path = self.data_dir / filename
            if file_path.exists():
                df = pd.read_csv(file_path)
                
                # Alan verilerini m2'den hectara çevir
                df['area_low_ha'] = df['area_10_m2'] / 10000  # 0.1-0.2 NDVI
                df['area_med_low_ha'] = df['area_20_m2'] / 10000  # 0.2-0.3 NDVI
                df['area_med_high_ha'] = df['area_30_m2'] / 10000  # 0.3-0.4 NDVI  
                df['area_high_ha'] = df['area_40_m2'] / 10000  # >0.4 NDVI
                
                # Toplam alan ve ağırlıklı ortalama NDVI hesapla
                df['total_area_ha'] = df['area_low_ha'] + df['area_med_low_ha'] + df['area_med_high_ha'] + df['area_high_ha']
                
                # Ağırlıklı ortalama NDVI (sınıf orta noktalarını kullanarak)
                df['weighted_avg_ndvi'] = (
                    df['area_low_ha'] * 0.15 +  # 0.1-0.2 arası orta nokta
                    df['area_med_low_ha'] * 0.25 +  # 0.2-0.3 arası orta nokta
                    df['area_med_high_ha'] * 0.35 +  # 0.3-0.4 arası orta nokta
                    df['area_high_ha'] * 0.45  # >0.4 için 0.45 varsayımı
                ) / df['total_area_ha']
                
                # Yüksek NDVI oranı (bitki sağlığı göstergesi)
                df['high_ndvi_ratio'] = (df['area_med_high_ha'] + df['area_high_ha']) / df['total_area_ha'] * 100
                
                # Bölge bilgisi ekle
                df['region'] = region
                
                all_data[region] = df
                print(f"✅ {region} verisi yüklendi: {len(df)} yıl")
            else:
                print(f"❌ {filename} bulunamadı!")
        
        # Tüm verileri birleştir
        self.combined_data = pd.concat(all_data.values(), ignore_index=True)
        return self.combined_data
    
    def calculate_trends(self):
        """Her bölge için trend analizi"""
        trends = {}
        
        for region in self.combined_data['region'].unique():
            region_data = self.combined_data[self.combined_data['region'] == region].copy()
            region_data = region_data.sort_values('year')
            
            # Linear trend (basit regresyon katsayısı)
            years = region_data['year'].values
            ndvi_values = region_data['weighted_avg_ndvi'].values
            high_ratio_values = region_data['high_ndvi_ratio'].values
            
            # NDVI trend
            ndvi_trend = np.polyfit(years, ndvi_values, 1)[0]  # slope
            
            # High NDVI ratio trend  
            ratio_trend = np.polyfit(years, high_ratio_values, 1)[0]
            
            # Son 5 yıl ortalaması vs ilk 5 yıl
            recent_avg = region_data.tail(5)['weighted_avg_ndvi'].mean()
            early_avg = region_data.head(5)['weighted_avg_ndvi'].mean()
            change_pct = ((recent_avg - early_avg) / early_avg) * 100
            
            trends[region] = {
                'ndvi_trend_per_year': ndvi_trend,
                'high_ratio_trend_per_year': ratio_trend,
                'early_period_avg_ndvi': early_avg,
                'recent_period_avg_ndvi': recent_avg,
                'total_change_percent': change_pct,
                'years_analyzed': len(region_data)
            }
            
        return trends
    
    def create_temporal_plots(self):
        """Zaman serisi grafikleri oluştur"""
        fig, axes = plt.subplots(2, 2, figsize=(15, 12))
        fig.suptitle('Sentinel-2 NDVI Temporal Analysis (2013-2024)', fontsize=16, fontweight='bold')
        
        # Renk paleti
        colors = {'Buldan_Kekik': '#228B22', 'Erdemli_Narenciye': '#FF8C00', 
                 'Kirklareli_Aycicegi': '#FFD700', 'Silifke': '#4169E1'}
        
        # 1. Ağırlıklı ortalama NDVI
        ax1 = axes[0,0]
        for region in self.combined_data['region'].unique():
            data = self.combined_data[self.combined_data['region'] == region]
            ax1.plot(data['year'], data['weighted_avg_ndvi'], 'o-', 
                    label=region.replace('_', ' '), color=colors.get(region, 'gray'), linewidth=2)
        ax1.set_title('Weighted Average NDVI Trends')
        ax1.set_xlabel('Year')
        ax1.set_ylabel('Weighted Avg NDVI')
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        
        # 2. Yüksek NDVI oranı
        ax2 = axes[0,1]
        for region in self.combined_data['region'].unique():
            data = self.combined_data[self.combined_data['region'] == region]
            ax2.plot(data['year'], data['high_ndvi_ratio'], 's-', 
                    label=region.replace('_', ' '), color=colors.get(region, 'gray'), linewidth=2)
        ax2.set_title('High NDVI Area Ratio (%)')
        ax2.set_xlabel('Year')
        ax2.set_ylabel('High NDVI Ratio (%)')
        ax2.legend()
        ax2.grid(True, alpha=0.3)
        
        # 3. Toplam analiz edilen alan
        ax3 = axes[1,0]
        for region in self.combined_data['region'].unique():
            data = self.combined_data[self.combined_data['region'] == region]
            ax3.plot(data['year'], data['total_area_ha'], '^-', 
                    label=region.replace('_', ' '), color=colors.get(region, 'gray'), linewidth=2)
        ax3.set_title('Total Analyzed Area (hectares)')
        ax3.set_xlabel('Year')
        ax3.set_ylabel('Area (ha)')
        ax3.legend()
        ax3.grid(True, alpha=0.3)
        
        # 4. NDVI sınıf dağılımı (en son yıl için)
        ax4 = axes[1,1]
        latest_year = self.combined_data['year'].max()
        latest_data = self.combined_data[self.combined_data['year'] == latest_year]
        
        x_pos = np.arange(len(latest_data))
        width = 0.2
        
        ax4.bar(x_pos - 1.5*width, latest_data['area_low_ha'], width, label='Low NDVI (0.1-0.2)', color='#CD5C5C', alpha=0.7)
        ax4.bar(x_pos - 0.5*width, latest_data['area_med_low_ha'], width, label='Med-Low (0.2-0.3)', color='#DAA520', alpha=0.7)
        ax4.bar(x_pos + 0.5*width, latest_data['area_med_high_ha'], width, label='Med-High (0.3-0.4)', color='#9ACD32', alpha=0.7)
        ax4.bar(x_pos + 1.5*width, latest_data['area_high_ha'], width, label='High NDVI (>0.4)', color='#228B22', alpha=0.7)
        
        ax4.set_title(f'NDVI Class Distribution ({int(latest_year)})')
        ax4.set_xlabel('Region')
        ax4.set_ylabel('Area (hectares)')
        ax4.set_xticks(x_pos)
        ax4.set_xticklabels([r.replace('_', '\n') for r in latest_data['region']], rotation=0)
        ax4.legend()
        
        plt.tight_layout()
        plt.savefig(self.output_dir / 'sentinel_ndvi_temporal_analysis.png', dpi=300, bbox_inches='tight')
        plt.close()
        
        print("📈 Temporal analiz grafiği kaydedildi")
    
    def create_summary_report(self, trends):
        """Özet rapor oluştur"""
        summary_data = []
        
        for region, trend_data in trends.items():
            latest_data = self.combined_data[
                (self.combined_data['region'] == region) & 
                (self.combined_data['year'] == self.combined_data['year'].max())
            ].iloc[0]
            
            summary_data.append({
                'Region': region.replace('_', ' '),
                'Years_Analyzed': trend_data['years_analyzed'],
                'Early_Period_Avg_NDVI': round(trend_data['early_period_avg_ndvi'], 3),
                'Recent_Period_Avg_NDVI': round(trend_data['recent_period_avg_ndvi'], 3),
                'Total_Change_Percent': round(trend_data['total_change_percent'], 1),
                'NDVI_Trend_per_Year': round(trend_data['ndvi_trend_per_year'], 4),
                'High_NDVI_Ratio_2024': round(latest_data['high_ndvi_ratio'], 1),
                'Total_Area_ha_2024': round(latest_data['total_area_ha'], 0)
            })
        
        summary_df = pd.DataFrame(summary_data)
        summary_df.to_csv(self.output_dir / 'sentinel_ndvi_summary.csv', index=False)
        
        print("\n📊 SENTINEL-2 NDVI ANALIZ ÖZETİ")
        print("=" * 60)
        print(summary_df.to_string(index=False))
        
        return summary_df
    
def main():
    print("🛰️ Sentinel-2 NDVI Temporal Analysis Başlıyor...")
    
    analyzer = SentinelNDVIAnalyzer()
    
    # Veri yükleme
    data = analyzer.load_and_process_data()
    print(f"✅ Toplam {len(data)} kayıt yüklendi")
    
    # Trend analizi
    trends = analyzer.calculate_trends()
    print("✅ Trend analizi tamamlandı")
    
    # Grafikler
    analyzer.create_temporal_plots()
    
    # Özet rapor
    summary = analyzer.create_summary_report(trends)
    
    print(f"\n🎯 Analiz tamamlandı! Sonuçlar: {analyzer.output_dir}")
    
    return analyzer, trends, summary

if __name__ == "__main__":
    analyzer, trends, summary = main()