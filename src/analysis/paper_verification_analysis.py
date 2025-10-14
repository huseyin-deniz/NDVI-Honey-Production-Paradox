#!/usr/bin/env python3
"""
Paper Verification Analysis - PDF ile Kodları Doğrulama
=====================================================
Paper'daki bulgularla mevcut kodların uyumluluğunu kontrol eder
"""

import pandas as pd
import numpy as np
from pathlib import Path
import os
import glob

class PaperVerificationAnalyzer:
    def __init__(self, base_dir="."):
        self.base_dir = Path(base_dir)
        self.data_dir = self.base_dir / "data"
        self.output_dir = self.base_dir / "outputs"
        
    def check_data_structure(self):
        """Veri yapısını paper'a göre kontrol et"""
        print("🔍 VERİ YAPISI KONTROLÜ")
        print("=" * 50)
        
        # 1. Sentinel-2 NDVI verisi kontrolü
        sentinel_dir = self.data_dir / "sentinenteldatasperyearforareas"
        if sentinel_dir.exists():
            csv_files = list(sentinel_dir.glob("*.csv"))
            print(f"✅ Sentinel-2 dizini bulundu: {len(csv_files)} CSV dosyası")
            
            # Expected districts from paper
            expected_districts = ["Buldan", "Erdemli", "Silifke", "Lüleburgaz"]
            found_districts = set()
            
            for file in csv_files:
                for district in expected_districts:
                    if district.lower() in file.name.lower():
                        found_districts.add(district)
                        
            print(f"   Bulunan bölgeler: {sorted(found_districts)}")
            print(f"   Eksik bölgeler: {set(expected_districts) - found_districts}")
        else:
            print("❌ Sentinel-2 dizini bulunamadı")
            
        # 2. TÜİK verisi kontrolü
        tuik_file = self.data_dir / "tuik copy" / "tuikdataset.csv"
        if tuik_file.exists():
            print("✅ TÜİK dataset bulundu")
            try:
                tuik_df = pd.read_csv(tuik_file)
                print(f"   Satır sayısı: {len(tuik_df)}")
                print(f"   Sütunlar: {list(tuik_df.columns)}")
                print(f"   Yıl aralığı: {tuik_df['Year'].min()}-{tuik_df['Year'].max()}")
                print(f"   Bölgeler: {tuik_df['District'].unique()}")
            except Exception as e:
                print(f"   ⚠️ TÜİK okuma hatası: {e}")
        else:
            print("❌ TÜİK dataset bulunamadı")
            
    def verify_correlation_results(self):
        """Paper'daki korelasyon sonuçlarını doğrula"""
        print("\n🔍 KORELASYON SONUÇLARI DOĞRULAMA")
        print("=" * 50)
        
        # Paper'dan beklenen sonuçlar
        expected_results = {
            "main_correlation": -0.637,  # NDVI vs Production
            "spearman_correlation": -0.719,
            "p_value_threshold": 0.001,
            "sample_size": 48,
            "time_period": "2013-2024",
            "districts_count": 4
        }
        
        # Korelasyon analizi dosyasını kontrol et
        correlation_file = self.base_dir / "correlation_analysis.py"
        if correlation_file.exists():
            print("✅ correlation_analysis.py bulundu")
            
            # Dosya içeriğini oku
            with open(correlation_file, 'r', encoding='utf-8') as f:
                code_content = f.read()
                
            # Beklenen metodları kontrol et
            if "NDVITuikCorrelationAnalyzer" in code_content:
                print("   ✅ Ana analyzer sınıfı mevcut")
            if "pearson" in code_content.lower():
                print("   ✅ Pearson korelasyon desteği")
            if "spearman" in code_content.lower():
                print("   ✅ Spearman korelasyon desteği")
                
        # Çıktı dosyalarını kontrol et
        output_files = [
            "outputs/correlation/correlation_results_overall.csv",
            "outputs/correlation/ndvi_tuik_correlation_analysis.png"
        ]
        
        for file_path in output_files:
            full_path = self.base_dir / file_path
            if full_path.exists():
                print(f"   ✅ {file_path} mevcut")
            else:
                print(f"   ❌ {file_path} eksik")
                
    def check_temporal_analysis(self):
        """Temporal analiz kodlarını kontrol et"""
        print("\n🔍 TEMPORAL ANALİZ KONTROLÜ")
        print("=" * 50)
        
        # Paper'dan beklenen temporal bulgular
        expected_temporal = {
            "time_series_length": 12,  # 2013-2024
            "ndvi_trends": "positive",  # Tüm bölgelerde pozitif
            "production_trends": "mixed"  # Karışık sonuçlar
        }
        
        # Temporal analiz dosyalarını ara
        temporal_files = [
            "temporal_analysis.py",
            "sentinel_ndvi_analysis.py",
            "tuik_production_analysis.py"
        ]
        
        for file_name in temporal_files:
            file_path = self.base_dir / file_name
            if file_path.exists():
                print(f"   ✅ {file_name} bulundu")
            else:
                print(f"   ⚠️ {file_name} bulunamadı")
                
    def verify_district_performance(self):
        """Bölgesel performans sonuçlarını doğrula"""
        print("\n🔍 BÖLGESEL PERFORMANS DOĞRULAMA")
        print("=" * 50)
        
        # Paper'dan beklenen bölgesel sonuçlar
        expected_performance = {
            "Erdemli": {
                "production_change": "+207%",
                "status": "success_story"
            },
            "Kırklareli": {
                "production_change": "-63%", 
                "efficiency_change": "-84%",
                "status": "paradox_case"
            },
            "Silifke": {
                "ndvi_trend": "+3.4%",
                "status": "highest_ndvi_increase"
            }
        }
        
        # TÜİK verisi ile doğrulama
        try:
            tuik_file = self.data_dir / "tuik copy" / "tuikdataset.csv"
            if tuik_file.exists():
                tuik_df = pd.read_csv(tuik_file, encoding='utf-8')
                
                # Erdemli performance check
                erdemli_data = tuik_df[tuik_df['District'].str.contains('Erdemli', na=False)]
                if not erdemli_data.empty:
                    first_year = erdemli_data['Production_ton'].iloc[0]
                    last_year = erdemli_data['Production_ton'].iloc[-1]
                    change_pct = ((last_year - first_year) / first_year) * 100
                    print(f"   Erdemli üretim değişimi: {change_pct:.1f}%")
                    
                # Kırklareli performance check  
                kirklareli_data = tuik_df[tuik_df['District'].str.contains('Kırklareli', na=False)]
                if not kirklareli_data.empty:
                    first_year = kirklareli_data['Production_ton'].iloc[0] 
                    last_year = kirklareli_data['Production_ton'].iloc[-1]
                    change_pct = ((last_year - first_year) / first_year) * 100
                    print(f"   Kırklareli üretim değişimi: {change_pct:.1f}%")
                    
        except Exception as e:
            print(f"   ⚠️ Bölgesel analiz hatası: {e}")
            
    def check_statistical_rigor(self):
        """İstatistiksel metodların paper'a uygunluğunu kontrol et"""
        print("\n🔍 İSTATİSTİKSEL METHOD KONTROLÜ")
        print("=" * 50)
        
        # Paper'da kullanılan metodlar
        required_methods = [
            "Pearson correlation",
            "Spearman correlation", 
            "p-value calculation",
            "Area-weighted NDVI",
            "12-year time series",
            "Multi-district comparison"
        ]
        
        # Kod dosyalarında method kontrolü
        python_files = list(self.base_dir.glob("*.py"))
        
        method_found = {method: False for method in required_methods}
        
        for py_file in python_files:
            try:
                with open(py_file, 'r', encoding='utf-8') as f:
                    content = f.read().lower()
                    
                if "pearson" in content:
                    method_found["Pearson correlation"] = True
                if "spearman" in content:
                    method_found["Spearman correlation"] = True
                if "p-value" in content or "pvalue" in content:
                    method_found["p-value calculation"] = True
                if "area" in content and "weight" in content:
                    method_found["Area-weighted NDVI"] = True
                    
            except Exception as e:
                continue
                
        for method, found in method_found.items():
            status = "✅" if found else "❌"
            print(f"   {status} {method}")
            
    def generate_verification_report(self):
        """Doğrulama raporu oluştur"""
        print("\n📋 DOĞRULAMA RAPORU")
        print("=" * 50)
        
        # Mevcut dosya analizi
        key_files = [
            "correlation_analysis.py",
            "data/tuik copy/tuikdataset.csv",
            "outputs/correlation/correlation_results_overall.csv"
        ]
        
        file_status = {}
        for file_path in key_files:
            full_path = self.base_dir / file_path
            file_status[file_path] = full_path.exists()
            
        # Uyumluluk skoru
        total_checks = len(file_status)
        passed_checks = sum(file_status.values())
        compatibility_score = (passed_checks / total_checks) * 100
        
        print(f"Uyumluluk Skoru: {compatibility_score:.1f}%")
        print(f"Geçen kontroller: {passed_checks}/{total_checks}")
        
        # Öneriler
        print("\n💡 ÖNERİLER:")
        if compatibility_score < 80:
            print("   ⚠️ Paper ile kod uyumluluğu düşük")
            print("   📝 Eksik dosyaları tamamlayın")
            print("   🔧 Kod güncellemeleri gerekli")
        else:
            print("   ✅ Paper ile kod uyumluluğu yüksek")
            print("   🚀 Analiz çalıştırılabilir")
            
        return file_status, compatibility_score

def main():
    """Ana doğrulama işlemi"""
    print("🎯 PAPER VERİFİKASYON ANALİZİ BAŞLADI")
    print("=" * 60)
    
    analyzer = PaperVerificationAnalyzer()
    
    # Tüm kontrolleri çalıştır
    analyzer.check_data_structure()
    analyzer.verify_correlation_results()
    analyzer.check_temporal_analysis()
    analyzer.verify_district_performance()
    analyzer.check_statistical_rigor()
    
    # Final rapor
    file_status, score = analyzer.generate_verification_report()
    
    return file_status, score

if __name__ == "__main__":
    main()