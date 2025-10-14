#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
TÜİK Honey Production Temporal Analysis (2013-2024)
==================================================
TÜİK bal üretim istatistiklerinin zaman serisi analizi ve trend değerlendirmesi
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

class TuikProductionAnalyzer:
    
    def __init__(self, data_file="../data/tuik copy/tuikdataset.csv", output_dir="../outputs/tuik"):
        self.data_file = Path(data_file)
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        # İlçe isim eşleşmeleri (encoding sorunları için)
        self.district_mapping = {
            'Denizli/Buldan': 'Buldan_Kekik',
            'K?rklareli/L�leburgaz': 'Kirklareli_Aycicegi',
            'Kırklareli/Lüleburgaz': 'Kirklareli_Aycicegi',
            'Mersin/Erdemli': 'Erdemli_Narenciye',
            'Mersin/Silifke': 'Silifke'
        }
        
    def load_and_process_data(self):
        """TÜİK verilerini yükle ve işle"""
        if not self.data_file.exists():
            raise FileNotFoundError(f"TÜİK veri dosyası bulunamadı: {self.data_file}")
        
        # Veri yükleme (encoding sorunları için)
        try:
            df = pd.read_csv(self.data_file, encoding='utf-8')
        except UnicodeDecodeError:
            try:
                df = pd.read_csv(self.data_file, encoding='latin-1')
            except UnicodeDecodeError:
                df = pd.read_csv(self.data_file, encoding='cp1254')
        print(f"✅ TÜİK verisi yüklendi: {len(df)} kayıt")
        
        # Veri temizleme ve dönüştürme
        df['Year'] = df['Year'].astype(int)
        df['Farm_count'] = pd.to_numeric(df['Farm_count'], errors='coerce')
        df['Production_ton'] = pd.to_numeric(df['Production_ton'], errors='coerce')
        df['Production_per_farm'] = pd.to_numeric(df['Production_per_farm'], errors='coerce')
        
        # İlçe isimlerini standartlaştır
        df['Region_Standard'] = df['District'].map(self.district_mapping)
        df['Region_Standard'] = df['Region_Standard'].fillna(df['District'])
        
        # Eksik veri kontrolü
        print(f"Eksik veriler:")
        print(f"- Farm_count: {df['Farm_count'].isna().sum()}")
        print(f"- Production_ton: {df['Production_ton'].isna().sum()}")
        print(f"- Production_per_farm: {df['Production_per_farm'].isna().sum()}")
        
        # Eksik verileri doldur veya çıkar
        df = df.dropna(subset=['Farm_count', 'Production_ton'])
        
        # Ek metrikler hesapla
        df['Production_per_farm_calc'] = df['Production_ton'] / df['Farm_count']
        df['Total_farm_efficiency'] = df['Production_ton'] / df['Farm_count'] * 1000  # kg per farm
        
        # Yıllık değişim oranları
        df = df.sort_values(['District', 'Year'])
        df['Production_growth'] = df.groupby('District')['Production_ton'].pct_change() * 100
        df['Farm_count_growth'] = df.groupby('District')['Farm_count'].pct_change() * 100
        
        self.data = df
        return df
    
    def calculate_production_trends(self):
        """Her ilçe için üretim trend analizi"""
        trends = {}
        
        for district in self.data['District'].unique():
            district_data = self.data[self.data['District'] == district].copy()
            district_data = district_data.sort_values('Year')
            
            if len(district_data) < 3:  # En az 3 yıl veri gerekli
                continue
                
            years = district_data['Year'].values
            production = district_data['Production_ton'].values
            farm_count = district_data['Farm_count'].values
            efficiency = district_data['Production_per_farm_calc'].values
            
            # Linear trend analysis
            production_trend = np.polyfit(years, production, 1)[0] if len(production) > 1 else 0
            farm_trend = np.polyfit(years, farm_count, 1)[0] if len(farm_count) > 1 else 0
            efficiency_trend = np.polyfit(years, efficiency, 1)[0] if len(efficiency) > 1 else 0
            
            # İlk ve son dönem karşılaştırması
            early_years = district_data.head(3)
            recent_years = district_data.tail(3)
            
            production_change = ((recent_years['Production_ton'].mean() - early_years['Production_ton'].mean()) 
                               / early_years['Production_ton'].mean()) * 100
            
            farm_change = ((recent_years['Farm_count'].mean() - early_years['Farm_count'].mean()) 
                          / early_years['Farm_count'].mean()) * 100
            
            efficiency_change = ((recent_years['Production_per_farm_calc'].mean() - early_years['Production_per_farm_calc'].mean()) 
                                / early_years['Production_per_farm_calc'].mean()) * 100
            
            # Varyasyon katsayısı (istikrar ölçüsü)
            production_cv = (district_data['Production_ton'].std() / district_data['Production_ton'].mean()) * 100
            
            trends[district] = {
                'years_analyzed': len(district_data),
                'production_trend_per_year': production_trend,
                'farm_trend_per_year': farm_trend,
                'efficiency_trend_per_year': efficiency_trend,
                'production_change_percent': production_change,
                'farm_change_percent': farm_change,
                'efficiency_change_percent': efficiency_change,
                'production_stability_cv': production_cv,
                'avg_production_ton': district_data['Production_ton'].mean(),
                'avg_farm_count': district_data['Farm_count'].mean(),
                'avg_efficiency_kg_per_farm': district_data['Production_per_farm_calc'].mean() * 1000,
                'max_production_year': district_data.loc[district_data['Production_ton'].idxmax(), 'Year'],
                'min_production_year': district_data.loc[district_data['Production_ton'].idxmin(), 'Year']
            }
            
        return trends
    
    def create_production_plots(self):
        """Üretim analizi grafikleri oluştur"""
        fig, axes = plt.subplots(2, 2, figsize=(16, 12))
        fig.suptitle('TÜİK Honey Production Analysis (2013-2024)', fontsize=16, fontweight='bold')
        
        # Renk paleti
        colors = {'Denizli/Buldan': '#228B22', 'Mersin/Erdemli': '#FF8C00', 
                 'K?rklareli/L�leburgaz': '#FFD700', 'Kırklareli/Lüleburgaz': '#FFD700',
                 'Mersin/Silifke': '#4169E1'}
        
        # 1. Toplam Üretim Trendi
        ax1 = axes[0,0]
        for district in self.data['District'].unique():
            data = self.data[self.data['District'] == district]
            color = colors.get(district, 'gray')
            ax1.plot(data['Year'], data['Production_ton'], 'o-', 
                    label=district.replace('/', '\n'), color=color, linewidth=2, markersize=6)
        ax1.set_title('Total Honey Production Trends')
        ax1.set_xlabel('Year')
        ax1.set_ylabel('Production (tons)')
        ax1.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
        ax1.grid(True, alpha=0.3)
        
        # 2. İşletme Sayısı Trendi
        ax2 = axes[0,1]
        for district in self.data['District'].unique():
            data = self.data[self.data['District'] == district]
            color = colors.get(district, 'gray')
            ax2.plot(data['Year'], data['Farm_count'], 's-', 
                    label=district.replace('/', '\n'), color=color, linewidth=2, markersize=6)
        ax2.set_title('Number of Honey Farms')
        ax2.set_xlabel('Year')
        ax2.set_ylabel('Farm Count')
        ax2.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
        ax2.grid(True, alpha=0.3)
        
        # 3. İşletme Başına Üretim Verimliliği
        ax3 = axes[1,0]
        for district in self.data['District'].unique():
            data = self.data[self.data['District'] == district]
            color = colors.get(district, 'gray')
            efficiency = data['Production_per_farm_calc'] * 1000  # kg'a çevir
            ax3.plot(data['Year'], efficiency, '^-', 
                    label=district.replace('/', '\n'), color=color, linewidth=2, markersize=6)
        ax3.set_title('Production Efficiency per Farm')
        ax3.set_xlabel('Year')
        ax3.set_ylabel('Production per Farm (kg)')
        ax3.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
        ax3.grid(True, alpha=0.3)
        
        # 4. 2024 Yılı Performans Karşılaştırması
        ax4 = axes[1,1]
        latest_year = self.data['Year'].max()
        latest_data = self.data[self.data['Year'] == latest_year]
        
        if len(latest_data) > 0:
            districts = latest_data['District'].str.replace('/', '\n')
            production = latest_data['Production_ton']
            farm_counts = latest_data['Farm_count']
            
            x_pos = np.arange(len(districts))
            width = 0.35
            
            ax4_twin = ax4.twinx()
            bars1 = ax4.bar(x_pos - width/2, production, width, label='Production (tons)', 
                           color='lightblue', alpha=0.7)
            bars2 = ax4_twin.bar(x_pos + width/2, farm_counts, width, label='Farm Count', 
                                color='lightcoral', alpha=0.7)
            
            ax4.set_title(f'Production vs Farm Count ({int(latest_year)})')
            ax4.set_xlabel('District')
            ax4.set_ylabel('Production (tons)', color='blue')
            ax4_twin.set_ylabel('Farm Count', color='red')
            ax4.set_xticks(x_pos)
            ax4.set_xticklabels(districts, rotation=45, ha='right')
            
            # Değerleri çubuklarda göster
            for bar, val in zip(bars1, production):
                ax4.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1, 
                        f'{val:.1f}', ha='center', va='bottom', fontsize=8)
            for bar, val in zip(bars2, farm_counts):
                ax4_twin.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 2, 
                             f'{int(val)}', ha='center', va='bottom', fontsize=8)
        
        plt.tight_layout()
        plt.savefig(self.output_dir / 'tuik_production_analysis.png', dpi=300, bbox_inches='tight')
        plt.close()
        
        print("📈 TÜİK üretim analizi grafiği kaydedildi")
    
    def create_efficiency_analysis(self):
        """Verimlilik analizi grafiği"""
        fig, axes = plt.subplots(1, 2, figsize=(14, 6))
        fig.suptitle('Honey Production Efficiency Analysis', fontsize=14, fontweight='bold')
        
        # 1. Yıllık Büyüme Oranları
        ax1 = axes[0]
        growth_data = self.data.dropna(subset=['Production_growth'])
        
        districts = growth_data['District'].unique()
        colors = plt.cm.Set3(np.linspace(0, 1, len(districts)))
        
        for i, district in enumerate(districts):
            district_growth = growth_data[growth_data['District'] == district]
            ax1.plot(district_growth['Year'], district_growth['Production_growth'], 
                    'o-', label=district.replace('/', '\n'), color=colors[i], linewidth=2)
        
        ax1.axhline(y=0, color='black', linestyle='--', alpha=0.5)
        ax1.set_title('Annual Production Growth Rate')
        ax1.set_xlabel('Year')
        ax1.set_ylabel('Growth Rate (%)')
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        
        # 2. Verimlilik Dağılımı (Box Plot)
        ax2 = axes[1]
        efficiency_data = []
        district_labels = []
        
        for district in self.data['District'].unique():
            district_data = self.data[self.data['District'] == district]
            efficiency = district_data['Production_per_farm_calc'] * 1000  # kg'a çevir
            efficiency_data.append(efficiency.values)
            district_labels.append(district.replace('/', '\n'))
        
        box_plot = ax2.boxplot(efficiency_data, labels=district_labels, patch_artist=True)
        colors = ['lightblue', 'lightgreen', 'lightcoral', 'lightyellow']
        for patch, color in zip(box_plot['boxes'], colors):
            patch.set_facecolor(color)
        
        ax2.set_title('Production Efficiency Distribution')
        ax2.set_ylabel('Production per Farm (kg)')
        ax2.tick_params(axis='x', rotation=45)
        ax2.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig(self.output_dir / 'tuik_efficiency_analysis.png', dpi=300, bbox_inches='tight')
        plt.close()
        
        print("📊 TÜİK verimlilik analizi grafiği kaydedildi")
    
    def create_summary_report(self, trends):
        """Özet rapor oluştur"""
        summary_data = []
        
        for district, trend_data in trends.items():
            latest_data = self.data[
                (self.data['District'] == district) & 
                (self.data['Year'] == self.data['Year'].max())
            ]
            
            if len(latest_data) > 0:
                latest_record = latest_data.iloc[0]
                
                summary_data.append({
                    'District': district,
                    'Years_Analyzed': trend_data['years_analyzed'],
                    'Avg_Production_Ton': round(trend_data['avg_production_ton'], 1),
                    'Avg_Farm_Count': round(trend_data['avg_farm_count'], 0),
                    'Avg_Efficiency_kg_per_farm': round(trend_data['avg_efficiency_kg_per_farm'], 1),
                    'Production_Change_Percent': round(trend_data['production_change_percent'], 1),
                    'Farm_Change_Percent': round(trend_data['farm_change_percent'], 1),
                    'Efficiency_Change_Percent': round(trend_data['efficiency_change_percent'], 1),
                    'Production_Trend_per_Year': round(trend_data['production_trend_per_year'], 2),
                    'Production_Stability_CV': round(trend_data['production_stability_cv'], 1),
                    'Peak_Production_Year': int(trend_data['max_production_year']),
                    'Lowest_Production_Year': int(trend_data['min_production_year']),
                    'Latest_Production_2024': round(latest_record['Production_ton'], 1),
                    'Latest_Farm_Count_2024': int(latest_record['Farm_count'])
                })
        
        summary_df = pd.DataFrame(summary_data)
        summary_df.to_csv(self.output_dir / 'tuik_production_summary.csv', index=False)
        
        print("\n🍯 TÜİK BAL ÜRETİM ANALİZ ÖZETİ")
        print("=" * 80)
        print(summary_df.to_string(index=False))
        
        return summary_df
    
    def export_district_data(self):
        """İlçe bazında detaylı veri export"""
        for district in self.data['District'].unique():
            district_data = self.data[self.data['District'] == district].copy()
            district_name = district.replace('/', '_').replace('?', 'i').replace('�', 'u')
            
            district_data_export = district_data[[
                'Year', 'Farm_count', 'Production_ton', 'Production_per_farm_calc',
                'Production_growth', 'Farm_count_growth'
            ]].copy()
            
            district_data_export.columns = [
                'Year', 'Farm_Count', 'Production_Ton', 'Production_per_Farm_Ton',
                'Production_Growth_Percent', 'Farm_Count_Growth_Percent'
            ]
            
            export_path = self.output_dir / f'{district_name}_detailed_data.csv'
            district_data_export.to_csv(export_path, index=False)
            print(f"📄 {district} detaylı verisi export edildi")

def main():
    print("🍯 TÜİK Honey Production Analysis Başlıyor...")
    
    analyzer = TuikProductionAnalyzer()
    
    # Veri yükleme ve işleme
    data = analyzer.load_and_process_data()
    print(f"✅ Toplam {len(data)} kayıt işlendi")
    
    # Trend analizi
    trends = analyzer.calculate_production_trends()
    print("✅ Üretim trend analizi tamamlandı")
    
    # Grafikler
    analyzer.create_production_plots()
    analyzer.create_efficiency_analysis()
    
    # Özet rapor
    summary = analyzer.create_summary_report(trends)
    
    # Detaylı veri export
    analyzer.export_district_data()
    
    print(f"\n🎯 TÜİK analizi tamamlandı! Sonuçlar: {analyzer.output_dir}")
    
    return analyzer, trends, summary

if __name__ == "__main__":
    analyzer, trends, summary = main()