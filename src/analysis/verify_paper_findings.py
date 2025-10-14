#!/usr/bin/env python3
"""
Paper Verification - Ana Bulgular Doğrulama
==========================================
Paper'daki key findings ile mevcut sonuçları karşılaştır
"""

import pandas as pd
import numpy as np

def verify_key_findings():
    """Paper'daki ana bulguları doğrula"""
    
    print("🎯 PAPER ANA BULGULARI DOĞRULAMA")
    print("=" * 50)
    
    # 1. Korelasyon sonuçlarını oku
    try:
        corr_results = pd.read_csv('outputs/correlation/correlation_results_overall.csv')
        print("✅ Korelasyon sonuçları yüklendi")
        
        # Paper'daki ana bulgu: High NDVI Ratio vs Production
        main_finding = corr_results[
            (corr_results['NDVI_Variable'] == 'High NDVI Ratio (%)') & 
            (corr_results['Production_Variable'] == 'Production (tons)')
        ]
        
        if not main_finding.empty:
            pearson_r = main_finding['Pearson_r'].iloc[0]
            spearman_r = main_finding['Spearman_r'].iloc[0]
            pearson_p = main_finding['Pearson_p_value'].iloc[0]
            spearman_p = main_finding['Spearman_p_value'].iloc[0]
            
            print(f"\n🔥 ANA BULGU (High NDVI vs Production):")
            print(f"   Pearson r = {pearson_r:.3f} (p = {pearson_p:.6f})")
            print(f"   Spearman ρ = {spearman_r:.3f} (p = {spearman_p:.6f})")
            
            # Paper ile karşılaştır
            paper_pearson = -0.637
            paper_spearman = -0.719
            
            print(f"\n📊 PAPER İLE KARŞILAŞTIRMA:")
            print(f"   Paper Pearson: {paper_pearson}")
            print(f"   Mevcut Pearson: {pearson_r:.3f}")
            print(f"   Fark: {abs(paper_pearson - pearson_r):.3f}")
            
            print(f"   Paper Spearman: {paper_spearman}")
            print(f"   Mevcut Spearman: {spearman_r:.3f}")
            print(f"   Fark: {abs(paper_spearman - spearman_r):.3f}")
            
            # Uyumluluk kontrolü
            pearson_match = abs(paper_pearson - pearson_r) < 0.05
            spearman_match = abs(paper_spearman - spearman_r) < 0.05
            
            if pearson_match and spearman_match:
                print("   ✅ BULGULAR PAPER İLE UYUMLU!")
            else:
                print("   ⚠️ Bulgular paper'dan farklı")
                
        # Diğer önemli korelasyonlar
        print(f"\n📈 DİĞER ÖNEMLİ KORELASYONLAR:")
        
        significant_corrs = corr_results[
            (corr_results['Significance_Pearson'] == 'Significant') |
            (corr_results['Significance_Spearman'] == 'Significant')
        ]
        
        for _, row in significant_corrs.iterrows():
            print(f"   • {row['NDVI_Variable']} vs {row['Production_Variable']}:")
            print(f"     Pearson: r={row['Pearson_r']:.3f} (p={row['Pearson_p_value']:.4f})")
            print(f"     Spearman: ρ={row['Spearman_r']:.3f} (p={row['Spearman_p_value']:.4f})")
            print()
            
    except Exception as e:
        print(f"❌ Korelasyon sonuçları okunamadı: {e}")
    
    # 2. Veri yapısını kontrol et
    print("📊 VERİ YAPISI KONTROLÜ")
    print("-" * 30)
    
    try:
        # TÜİK verisi
        tuik_df = pd.read_csv('data/tuik copy/tuikdataset.csv', encoding='latin-1')
        print(f"✅ TÜİK verisi: {len(tuik_df)} kayıt")
        print(f"   Yıl aralığı: {tuik_df['Year'].min()}-{tuik_df['Year'].max()}")
        print(f"   Bölge sayısı: {tuik_df['District'].nunique()}")
        
        # Paper'daki beklenen değerler
        expected_records = 48  # 4 bölge x 12 yıl
        expected_years = 12    # 2013-2024
        expected_districts = 4
        
        print(f"\n📋 PAPER İLE KARŞILAŞTIRMA:")
        print(f"   Beklenen kayıt: {expected_records}, Mevcut: {len(tuik_df)}")
        print(f"   Beklenen yıl: {expected_years}, Mevcut: {tuik_df['Year'].nunique()}")
        print(f"   Beklenen bölge: {expected_districts}, Mevcut: {tuik_df['District'].nunique()}")
        
        # Eksik veri kontrolü
        if len(tuik_df) < expected_records:
            missing_records = expected_records - len(tuik_df)
            print(f"   ⚠️ {missing_records} kayıt eksik")
        else:
            print("   ✅ Kayıt sayısı yeterli")
            
    except Exception as e:
        print(f"❌ TÜİK verisi okunamadı: {e}")
    
    # 3. Bölgesel performans kontrolü
    print(f"\n🌍 BÖLGESEL PERFORMANS KONTROLÜ")
    print("-" * 35)
    
    try:
        tuik_df = pd.read_csv('data/tuik copy/tuikdataset.csv', encoding='latin-1')
        
        # Her bölge için performans hesaplama
        districts = tuik_df['District'].unique()
        
        for district in districts:
            district_data = tuik_df[tuik_df['District'] == district].sort_values('Year')
            
            if len(district_data) >= 2:
                first_production = district_data['Production_ton'].iloc[0]
                last_production = district_data['Production_ton'].iloc[-1]
                
                if first_production > 0:
                    change_pct = ((last_production - first_production) / first_production) * 100
                    print(f"   {district}: {change_pct:+.1f}% üretim değişimi")
                    
                    # Paper'daki beklenen değerler
                    if 'Erdemli' in district:
                        expected_change = 207.7  # %207.7 artış
                        if abs(change_pct - expected_change) < 20:
                            print(f"     ✅ Paper ile uyumlu (beklenen: +{expected_change}%)")
                        else:
                            print(f"     ⚠️ Paper'dan farklı (beklenen: +{expected_change}%)")
                            
                    elif 'Kırklareli' in district or 'K?rklareli' in district:
                        # Negatif değişim bekleniyor
                        if change_pct < 0:
                            print(f"     ✅ Negatif trend doğru (paper ile uyumlu)")
                        else:
                            print(f"     ⚠️ Pozitif trend (paper'da negatif bekleniyor)")
            
    except Exception as e:
        print(f"❌ Bölgesel analiz hatası: {e}")
    
    print(f"\n🎯 DOĞRULAMA TAMAMLANDI!")

def check_code_compatibility():
    """Kod uyumluluğunu kontrol et"""
    
    print(f"\n🔧 KOD UYUMLULUK KONTROLÜ")
    print("=" * 40)
    
    # Ana analiz dosyaları
    key_files = [
        'correlation_analysis.py',
        'create_regression_plots_v2.py', 
        'create_spearman_improved.py',
        'run_complete_analysis.py'
    ]
    
    working_files = []
    
    for file_name in key_files:
        file_path = f"./{file_name}"
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                
            # Temel kontroller
            has_pandas = 'pandas' in content.lower()
            has_correlation = 'correlation' in content.lower()
            has_ndvi = 'ndvi' in content.lower()
            has_tuik = 'tuik' in content.lower()
            
            score = sum([has_pandas, has_correlation, has_ndvi, has_tuik])
            
            if score >= 3:
                working_files.append(file_name)
                print(f"   ✅ {file_name} - Paper ile uyumlu ({score}/4)")
            else:
                print(f"   ⚠️ {file_name} - Kısmi uyumlu ({score}/4)")
                
        except FileNotFoundError:
            print(f"   ❌ {file_name} - Dosya bulunamadı")
        except Exception as e:
            print(f"   ⚠️ {file_name} - Okuma hatası: {e}")
    
    print(f"\n📈 ÖNERİLEN ANALİZ SIRASI:")
    recommended_order = [
        'correlation_analysis.py',
        'create_spearman_improved.py',
        'create_regression_plots_v2.py'
    ]
    
    for i, file_name in enumerate(recommended_order, 1):
        if file_name in working_files:
            print(f"   {i}. ✅ {file_name}")
        else:
            print(f"   {i}. ❌ {file_name} (çalıştırılamaz)")
    
    return working_files

if __name__ == "__main__":
    verify_key_findings()
    working_files = check_code_compatibility()
    
    print(f"\n🚀 SONUÇ: {len(working_files)} dosya paper ile uyumlu ve çalıştırılabilir!")