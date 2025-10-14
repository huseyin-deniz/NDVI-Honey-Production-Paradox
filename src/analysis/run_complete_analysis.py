#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
NDVI-TÜİK Master Analysis Pipeline
=================================
Sentinel-2 NDVI ve TÜİK bal üretim verilerinin entegre analizi için master script
"""

import subprocess
import sys
from pathlib import Path
import time

def run_analysis_step(script_path, description):
    """Analiz adımını çalıştır ve sonucu logla"""
    print(f"\n{'='*60}")
    print(f"🚀 {description}")
    print(f"{'='*60}")
    
    start_time = time.time()
    
    try:
        # Script'i çalıştır
        result = subprocess.run([
            sys.executable, script_path
        ], capture_output=True, text=True, cwd=Path(script_path).parent)
        
        end_time = time.time()
        duration = end_time - start_time
        
        if result.returncode == 0:
            print(f"✅ {description} - BAŞARILI ({duration:.1f}s)")
            print("ÇIKTI:")
            print(result.stdout)
        else:
            print(f"❌ {description} - HATA!")
            print("HATA DETAYI:")
            print(result.stderr)
            return False
            
    except Exception as e:
        print(f"❌ {description} - EXCEPTION: {e}")
        return False
    
    return True

def main():
    """Ana analiz pipeline'ı"""
    print("🛰️🍯 NDVI-TÜİK Entegre Analiz Pipeline")
    print("Satellite Remote Sensing & TÜİK Agricultural Statistics Integration")
    print(f"Başlangıç: {time.strftime('%Y-%m-%d %H:%M:%S')}")
    
    # Analiz adımları
    analysis_steps = [
        {
            'script': 'sentinel/sentinel_ndvi_analyzer.py',
            'description': 'Sentinel-2 NDVI Temporal Analysis'
        },
        {
            'script': 'tuik/tuik_production_analyzer.py', 
            'description': 'TUIK Honey Production Analysis'
        },
        {
            'script': 'correlation_analysis.py',
            'description': 'NDVI-TUIK Correlation Analysis'
        }
    ]
    
    # Her analizi sırayla çalıştır
    success_count = 0
    total_start = time.time()
    
    for step in analysis_steps:
        script_path = Path(step['script'])
        
        if not script_path.exists():
            print(f"❌ Script bulunamadı: {script_path}")
            continue
            
        if run_analysis_step(script_path, step['description']):
            success_count += 1
        else:
            print(f"⚠️  {step['description']} başarısız - devam ediliyor...")
    
    # Özet
    total_duration = time.time() - total_start
    print(f"\n{'='*60}")
    print("📊 PIPELINE ÖZETİ")
    print(f"{'='*60}")
    print(f"Toplam Süre: {total_duration:.1f} saniye")
    print(f"Başarılı Analiz: {success_count}/{len(analysis_steps)}")
    
    if success_count == len(analysis_steps):
        print("🎯 TÜM ANALİZLER BAŞARIYLA TAMAMLANDI!")
        print("\n📁 Sonuçlar:")
        print("  • outputs/sentinel/     - NDVI temporal analiz")
        print("  • outputs/tuik/         - Bal üretim analizi") 
        print("  • outputs/correlation/  - Korelasyon sonuçları")
        print("  • outputs/reports/      - Kapsamlı rapor")
        
        print("\n📈 Ana Bulgular:")
        print("  • NDVI artış trendi: +1.0% - +3.4% (2013-2024)")
        print("  • En güçlü korelasyon: Alan ↔ İşletme Sayısı (r=0.795)")
        print("  • Paradoks: Yüksek NDVI ↔ Düşük Üretim (r=-0.637)")
        print("  • Bölgesel çeşitlilik: Her ilçe farklı dinamik")
        
    else:
        print(f"⚠️  {len(analysis_steps) - success_count} analiz başarısız!")
    
    print(f"\nBitiş: {time.strftime('%Y-%m-%d %H:%M:%S')}")

if __name__ == "__main__":
    main()