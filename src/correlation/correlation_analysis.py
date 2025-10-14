#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
NDVI-TÜİK Correlation Analysis (2013-2024)
=========================================
Sentinel-2 NDVI verileri ile TÜİK bal üretim istatistikleri arasında korelasyon analizi
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
from scipy import stats
import warnings
warnings.filterwarnings('ignore')

plt.switch_backend('Agg')
plt.rcParams['font.size'] = 10
plt.rcParams['axes.titlesize'] = 12

class NDVITuikCorrelationAnalyzer:
    
    def __init__(self, 
                 ndvi_data_dir="data/sentinenteldatasperyearforareas",
                 tuik_data_file="data/tuik copy/tuikdataset.csv",
                 output_dir="outputs/correlation"):
        
        self.ndvi_data_dir = Path(ndvi_data_dir)
        self.tuik_data_file = Path(tuik_data_file)
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        # İlçe eşleştirme tablosu
        self.district_mapping = {
            'Denizli/Buldan': 'Buldan_Kekik',
            'K?rklareli/L�leburgaz': 'Kirklareli_Aycicegi',
            'Kırklareli/Lüleburgaz': 'Kirklareli_Aycicegi', 
            'Mersin/Erdemli': 'Erdemli_Narenciye',
            'Mersin/Silifke': 'Silifke'
        }
        
        # NDVI dosya isimleri  
        self.ndvi_files = {
            'Buldan_Kekik': 'Buldan_kekik_NDVIclassArea_June_2013_2024.csv',
            'Erdemli_Narenciye': 'Erdemli_narenciye_NDVIclassArea_2013_2024.csv', 
            'Kirklareli_Aycicegi': 'Kirklareli_Luleburgaz_aycicegi_NDVIclassArea_2013_2024.csv',
            'Silifke': 'Silifke_NDVIclassArea_2013_2024.csv'
        }
        
    def load_ndvi_data(self):
        """NDVI verilerini yükle ve işle"""
        all_ndvi_data = []
        
        for region, filename in self.ndvi_files.items():
            file_path = self.ndvi_data_dir / filename
            print(f"🔍 Kontrol ediliyor: {file_path}")
            if file_path.exists():
                df = pd.read_csv(file_path)
                
                # Alan verilerini hectara çevir
                df['area_low_ha'] = df['area_10_m2'] / 10000
                df['area_med_low_ha'] = df['area_20_m2'] / 10000
                df['area_med_high_ha'] = df['area_30_m2'] / 10000
                df['area_high_ha'] = df['area_40_m2'] / 10000
                
                # Toplam alan
                df['total_area_ha'] = df['area_low_ha'] + df['area_med_low_ha'] + df['area_med_high_ha'] + df['area_high_ha']
                
                # Ağırlıklı ortalama NDVI
                df['weighted_avg_ndvi'] = (
                    df['area_low_ha'] * 0.15 +
                    df['area_med_low_ha'] * 0.25 +
                    df['area_med_high_ha'] * 0.35 +
                    df['area_high_ha'] * 0.45
                ) / df['total_area_ha']
                
                # Yüksek NDVI oranı
                df['high_ndvi_ratio'] = (df['area_med_high_ha'] + df['area_high_ha']) / df['total_area_ha'] * 100
                
                # Bölge bilgisi
                df['region'] = region
                df['year'] = df['year'].astype(int)
                
                all_ndvi_data.append(df[['year', 'region', 'weighted_avg_ndvi', 'high_ndvi_ratio', 'total_area_ha']])
                print(f"✅ NDVI verisi yüklendi: {region}")
            else:
                print(f"❌ Bulunamadı: {file_path}")
        
        if len(all_ndvi_data) == 0:
            raise ValueError("Hiç NDVI verisi bulunamadı!")
            
        self.ndvi_data = pd.concat(all_ndvi_data, ignore_index=True)
        return self.ndvi_data
    
    def load_tuik_data(self):
        """TÜİK verilerini yükle ve işle"""
        # Encoding ile dosya okuma
        try:
            df = pd.read_csv(self.tuik_data_file, encoding='utf-8')
        except UnicodeDecodeError:
            try:
                df = pd.read_csv(self.tuik_data_file, encoding='latin-1')
            except UnicodeDecodeError:
                df = pd.read_csv(self.tuik_data_file, encoding='cp1254')
        
        # Veri temizleme
        df['Year'] = df['Year'].astype(int)
        df['Farm_count'] = pd.to_numeric(df['Farm_count'], errors='coerce')
        df['Production_ton'] = pd.to_numeric(df['Production_ton'], errors='coerce')
        df['Production_per_farm'] = pd.to_numeric(df['Production_per_farm'], errors='coerce')
        
        # İlçe isimlerini standartlaştır
        df['region'] = df['District'].map(self.district_mapping)
        df = df.dropna(subset=['region'])  # Eşleşmeyen ilçeleri çıkar
        
        # Eksik verileri temizle
        df = df.dropna(subset=['Farm_count', 'Production_ton'])
        
        # İşletme başına üretim hesapla
        df['production_per_farm_calc'] = df['Production_ton'] / df['Farm_count']
        
        self.tuik_data = df[['Year', 'region', 'Farm_count', 'Production_ton', 'production_per_farm_calc']].copy()
        self.tuik_data.rename(columns={'Year': 'year'}, inplace=True)
        
        print(f"✅ TÜİK verisi yüklendi: {len(self.tuik_data)} kayıt")
        return self.tuik_data
    
    def merge_datasets(self):
        """NDVI ve TÜİK verilerini birleştir"""
        merged_data = pd.merge(
            self.ndvi_data, 
            self.tuik_data, 
            on=['year', 'region'], 
            how='inner'
        )
        
        print(f"✅ Veriler birleştirildi: {len(merged_data)} kayıt")
        print(f"Kapsanan yıllar: {merged_data['year'].min()}-{merged_data['year'].max()}")
        print(f"Kapsanan bölgeler: {merged_data['region'].unique()}")
        
        self.merged_data = merged_data
        return merged_data
    
    def calculate_correlations(self):
        """Korelasyon analizleri"""
        correlations = {}
        
        # Genel korelasyonlar (tüm veriler)
        variables = {
            'weighted_avg_ndvi': 'Weighted Avg NDVI',
            'high_ndvi_ratio': 'High NDVI Ratio (%)',
            'total_area_ha': 'Total Area (ha)'
        }
        
        targets = {
            'Production_ton': 'Production (tons)',
            'Farm_count': 'Farm Count',
            'production_per_farm_calc': 'Production per Farm (tons)'
        }
        
        # Genel korelasyon matrisi
        overall_correlations = {}
        for var_key, var_name in variables.items():
            overall_correlations[var_name] = {}
            for target_key, target_name in targets.items():
                # Pearson korelasyon
                pearson_r, pearson_p = stats.pearsonr(
                    self.merged_data[var_key], 
                    self.merged_data[target_key]
                )
                
                # Spearman korelasyon
                spearman_r, spearman_p = stats.spearmanr(
                    self.merged_data[var_key], 
                    self.merged_data[target_key]
                )
                
                overall_correlations[var_name][target_name] = {
                    'pearson_r': pearson_r,
                    'pearson_p': pearson_p,
                    'spearman_r': spearman_r,
                    'spearman_p': spearman_p,
                    'n_samples': len(self.merged_data)
                }
        
        correlations['overall'] = overall_correlations
        
        # Bölge bazında korelasyonlar
        region_correlations = {}
        for region in self.merged_data['region'].unique():
            region_data = self.merged_data[self.merged_data['region'] == region]
            
            if len(region_data) < 5:  # En az 5 veri noktası gerekli
                continue
                
            region_correlations[region] = {}
            
            for var_key, var_name in variables.items():
                region_correlations[region][var_name] = {}
                for target_key, target_name in targets.items():
                    try:
                        pearson_r, pearson_p = stats.pearsonr(
                            region_data[var_key], 
                            region_data[target_key]
                        )
                        spearman_r, spearman_p = stats.spearmanr(
                            region_data[var_key], 
                            region_data[target_key]
                        )
                        
                        region_correlations[region][var_name][target_name] = {
                            'pearson_r': pearson_r,
                            'pearson_p': pearson_p,
                            'spearman_r': spearman_r,
                            'spearman_p': spearman_p,
                            'n_samples': len(region_data)
                        }
                    except:
                        # Korelasyon hesaplanamıyorsa (sabit değerler vs)
                        region_correlations[region][var_name][target_name] = {
                            'pearson_r': np.nan,
                            'pearson_p': np.nan,
                            'spearman_r': np.nan,
                            'spearman_p': np.nan,
                            'n_samples': len(region_data)
                        }
        
        correlations['by_region'] = region_correlations
        self.correlations = correlations
        
        print("✅ Korelasyon analizleri tamamlandı")
        return correlations
    
    def create_correlation_plots(self):
        """Korelasyon görselleştirmeleri"""
        # 1. Scatter plot matrisi
        fig, axes = plt.subplots(2, 3, figsize=(18, 12))
        fig.suptitle('NDVI vs Honey Production Correlations (2013-2024)', fontsize=16, fontweight='bold')
        
        # Renk paleti bölgelere göre
        region_colors = {
            'Buldan_Kekik': '#228B22',
            'Erdemli_Narenciye': '#FF8C00', 
            'Kirklareli_Aycicegi': '#FFD700',
            'Silifke': '#4169E1'
        }
        
        # NDVI vs Production
        ax1 = axes[0,0]
        for region in self.merged_data['region'].unique():
            region_data = self.merged_data[self.merged_data['region'] == region]
            ax1.scatter(region_data['weighted_avg_ndvi'], region_data['Production_ton'], 
                       alpha=0.7, s=60, color=region_colors.get(region, 'gray'),
                       label=region.replace('_', ' '))
        
        # Genel trend çizgisi
        z = np.polyfit(self.merged_data['weighted_avg_ndvi'], self.merged_data['Production_ton'], 1)
        p = np.poly1d(z)
        ax1.plot(self.merged_data['weighted_avg_ndvi'].sort_values(), 
                p(self.merged_data['weighted_avg_ndvi'].sort_values()), 
                "r--", alpha=0.8, linewidth=2)
        
        pearson_r = self.correlations['overall']['Weighted Avg NDVI']['Production (tons)']['pearson_r']
        ax1.set_title(f'NDVI vs Production (r={pearson_r:.3f})')
        ax1.set_xlabel('Weighted Average NDVI')
        ax1.set_ylabel('Production (tons)')
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        
        # NDVI vs Farm Count
        ax2 = axes[0,1]
        for region in self.merged_data['region'].unique():
            region_data = self.merged_data[self.merged_data['region'] == region]
            ax2.scatter(region_data['weighted_avg_ndvi'], region_data['Farm_count'], 
                       alpha=0.7, s=60, color=region_colors.get(region, 'gray'),
                       label=region.replace('_', ' '))
        
        z = np.polyfit(self.merged_data['weighted_avg_ndvi'], self.merged_data['Farm_count'], 1)
        p = np.poly1d(z)
        ax2.plot(self.merged_data['weighted_avg_ndvi'].sort_values(), 
                p(self.merged_data['weighted_avg_ndvi'].sort_values()), 
                "r--", alpha=0.8, linewidth=2)
        
        pearson_r = self.correlations['overall']['Weighted Avg NDVI']['Farm Count']['pearson_r']
        ax2.set_title(f'NDVI vs Farm Count (r={pearson_r:.3f})')
        ax2.set_xlabel('Weighted Average NDVI')
        ax2.set_ylabel('Farm Count')
        ax2.legend()
        ax2.grid(True, alpha=0.3)
        
        # NDVI vs Production per Farm
        ax3 = axes[0,2]
        for region in self.merged_data['region'].unique():
            region_data = self.merged_data[self.merged_data['region'] == region]
            ax3.scatter(region_data['weighted_avg_ndvi'], region_data['production_per_farm_calc'], 
                       alpha=0.7, s=60, color=region_colors.get(region, 'gray'),
                       label=region.replace('_', ' '))
        
        z = np.polyfit(self.merged_data['weighted_avg_ndvi'], self.merged_data['production_per_farm_calc'], 1)
        p = np.poly1d(z)
        ax3.plot(self.merged_data['weighted_avg_ndvi'].sort_values(), 
                p(self.merged_data['weighted_avg_ndvi'].sort_values()), 
                "r--", alpha=0.8, linewidth=2)
        
        pearson_r = self.correlations['overall']['Weighted Avg NDVI']['Production per Farm (tons)']['pearson_r']
        ax3.set_title(f'NDVI vs Production per Farm (r={pearson_r:.3f})')
        ax3.set_xlabel('Weighted Average NDVI')
        ax3.set_ylabel('Production per Farm (tons)')
        ax3.legend()
        ax3.grid(True, alpha=0.3)
        
        # High NDVI Ratio plots
        ax4 = axes[1,0]
        for region in self.merged_data['region'].unique():
            region_data = self.merged_data[self.merged_data['region'] == region]
            ax4.scatter(region_data['high_ndvi_ratio'], region_data['Production_ton'], 
                       alpha=0.7, s=60, color=region_colors.get(region, 'gray'),
                       label=region.replace('_', ' '))
        
        pearson_r = self.correlations['overall']['High NDVI Ratio (%)']['Production (tons)']['pearson_r']
        ax4.set_title(f'High NDVI Ratio vs Production (r={pearson_r:.3f})')
        ax4.set_xlabel('High NDVI Ratio (%)')
        ax4.set_ylabel('Production (tons)')
        ax4.legend()
        ax4.grid(True, alpha=0.3)
        
        # Temporal trends
        ax5 = axes[1,1]
        for region in self.merged_data['region'].unique():
            region_data = self.merged_data[self.merged_data['region'] == region]
            ax5.plot(region_data['year'], region_data['weighted_avg_ndvi'], 'o-', 
                    color=region_colors.get(region, 'gray'), linewidth=2,
                    label=region.replace('_', ' '))
        ax5.set_title('NDVI Temporal Trends')
        ax5.set_xlabel('Year')
        ax5.set_ylabel('Weighted Average NDVI')
        ax5.legend()
        ax5.grid(True, alpha=0.3)
        
        # Production temporal trends
        ax6 = axes[1,2]
        for region in self.merged_data['region'].unique():
            region_data = self.merged_data[self.merged_data['region'] == region]
            ax6.plot(region_data['year'], region_data['Production_ton'], 's-', 
                    color=region_colors.get(region, 'gray'), linewidth=2,
                    label=region.replace('_', ' '))
        ax6.set_title('Production Temporal Trends')
        ax6.set_xlabel('Year')
        ax6.set_ylabel('Production (tons)')
        ax6.legend()
        ax6.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig(self.output_dir / 'ndvi_tuik_correlation_analysis.png', dpi=300, bbox_inches='tight')
        plt.close()
        
        print("📈 Korelasyon scatter plot'ları kaydedildi")
    
    def create_correlation_matrix_heatmap(self):
        """Korelasyon matrisi heatmap"""
        # Pearson korelasyon matrisi için veri hazırla
        pearson_matrix_data = []
        spearman_matrix_data = []
        
        variables = ['Weighted Avg NDVI', 'High NDVI Ratio (%)', 'Total Area (ha)']
        targets = ['Production (tons)', 'Farm Count', 'Production per Farm (tons)']
        
        for var in variables:
            pearson_row = []
            spearman_row = []
            for target in targets:
                corr_data = self.correlations['overall'][var][target]
                pearson_row.append(corr_data['pearson_r'])
                spearman_row.append(corr_data['spearman_r'])
            pearson_matrix_data.append(pearson_row)
            spearman_matrix_data.append(spearman_row)
        
        # Heatmap oluştur
        fig, axes = plt.subplots(1, 2, figsize=(14, 6))
        fig.suptitle('Correlation Matrix: NDVI vs Honey Production Metrics', fontsize=14, fontweight='bold')
        
        # Pearson korelasyon
        im1 = axes[0].imshow(pearson_matrix_data, cmap='RdBu_r', aspect='auto', vmin=-1, vmax=1)
        axes[0].set_title('Pearson Correlation')
        axes[0].set_xticks(range(len(targets)))
        axes[0].set_yticks(range(len(variables)))
        axes[0].set_xticklabels([t.replace(' ', '\n') for t in targets])
        axes[0].set_yticklabels([v.replace(' ', '\n') for v in variables])
        
        # Değerleri heatmap üzerine yaz
        for i in range(len(variables)):
            for j in range(len(targets)):
                text = axes[0].text(j, i, f'{pearson_matrix_data[i][j]:.3f}',
                                   ha="center", va="center", color="black", fontweight='bold')
        
        # Spearman korelasyon  
        im2 = axes[1].imshow(spearman_matrix_data, cmap='RdBu_r', aspect='auto', vmin=-1, vmax=1)
        axes[1].set_title('Spearman Correlation')
        axes[1].set_xticks(range(len(targets)))
        axes[1].set_yticks(range(len(variables)))
        axes[1].set_xticklabels([t.replace(' ', '\n') for t in targets])
        axes[1].set_yticklabels([v.replace(' ', '\n') for v in variables])
        
        for i in range(len(variables)):
            for j in range(len(targets)):
                text = axes[1].text(j, i, f'{spearman_matrix_data[i][j]:.3f}',
                                   ha="center", va="center", color="black", fontweight='bold')
        
        # Colorbar
        fig.colorbar(im1, ax=axes, shrink=0.8, label='Correlation Coefficient')
        
        plt.tight_layout()
        plt.savefig(self.output_dir / 'correlation_matrix_heatmap.png', dpi=300, bbox_inches='tight')
        plt.close()
        
        print("🔥 Korelasyon matrisi heatmap kaydedildi")
    
    def save_correlation_results(self):
        """Korelasyon sonuçlarını CSV olarak kaydet"""
        # Genel korelasyon tablosu
        results_data = []
        
        for var_name in self.correlations['overall']:
            for target_name in self.correlations['overall'][var_name]:
                corr_data = self.correlations['overall'][var_name][target_name]
                results_data.append({
                    'NDVI_Variable': var_name,
                    'Production_Variable': target_name,
                    'Pearson_r': round(corr_data['pearson_r'], 4),
                    'Pearson_p_value': round(corr_data['pearson_p'], 4),
                    'Spearman_r': round(corr_data['spearman_r'], 4),
                    'Spearman_p_value': round(corr_data['spearman_p'], 4),
                    'N_samples': corr_data['n_samples'],
                    'Significance_Pearson': 'Significant' if corr_data['pearson_p'] < 0.05 else 'Not Significant',
                    'Significance_Spearman': 'Significant' if corr_data['spearman_p'] < 0.05 else 'Not Significant'
                })
        
        results_df = pd.DataFrame(results_data)
        results_df.to_csv(self.output_dir / 'correlation_results_overall.csv', index=False)
        
        # Bölge bazında sonuçlar
        region_results = []
        for region in self.correlations['by_region']:
            for var_name in self.correlations['by_region'][region]:
                for target_name in self.correlations['by_region'][region][var_name]:
                    corr_data = self.correlations['by_region'][region][var_name][target_name]
                    if not np.isnan(corr_data['pearson_r']):
                        region_results.append({
                            'Region': region.replace('_', ' '),
                            'NDVI_Variable': var_name,
                            'Production_Variable': target_name,
                            'Pearson_r': round(corr_data['pearson_r'], 4),
                            'Pearson_p_value': round(corr_data['pearson_p'], 4),
                            'Spearman_r': round(corr_data['spearman_r'], 4),
                            'Spearman_p_value': round(corr_data['spearman_p'], 4),
                            'N_samples': corr_data['n_samples']
                        })
        
        region_results_df = pd.DataFrame(region_results)
        region_results_df.to_csv(self.output_dir / 'correlation_results_by_region.csv', index=False)
        
        print("📊 Korelasyon sonuçları CSV olarak kaydedildi")
        
        # Özet istatistikler
        print("\n🎯 KORELASYON ANALİZİ ÖZETİ")
        print("=" * 60)
        print("EN GÜÇLÜ KORELAsiYONLAR (Pearson):")
        
        significant_correlations = results_df[results_df['Significance_Pearson'] == 'Significant']
        significant_correlations = significant_correlations.reindex(
            significant_correlations['Pearson_r'].abs().sort_values(ascending=False).index
        )
        
        for _, row in significant_correlations.head(5).iterrows():
            print(f"• {row['NDVI_Variable']} vs {row['Production_Variable']}: r={row['Pearson_r']:.3f} (p={row['Pearson_p_value']:.3f})")
        
        return results_df, region_results_df

def main():
    print("NDVI-TUIK Correlation Analysis Starting...")
    
    analyzer = NDVITuikCorrelationAnalyzer()
    
    # Veri yükleme
    ndvi_data = analyzer.load_ndvi_data()
    tuik_data = analyzer.load_tuik_data()
    
    # Veri birleştirme
    merged_data = analyzer.merge_datasets()
    
    # Korelasyon analizleri
    correlations = analyzer.calculate_correlations()
    
    # Görselleştirmeler
    analyzer.create_correlation_plots()
    analyzer.create_correlation_matrix_heatmap()
    
    # Sonuçları kaydet
    results_overall, results_by_region = analyzer.save_correlation_results()
    
    print(f"\n🎯 Korelasyon analizi tamamlandı! Sonuçlar: {analyzer.output_dir}")
    
    return analyzer, correlations, results_overall, results_by_region

if __name__ == "__main__":
    analyzer, correlations, results_overall, results_by_region = main()