#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Markdown to Word Converter
=========================
Paper analiz sonuçlarını Word formatında oluşturur
"""

import markdown
from pathlib import Path
import re

def markdown_to_html(md_file):
    """Markdown dosyasını HTML'e çevir"""
    with open(md_file, 'r', encoding='utf-8') as f:
        md_content = f.read()
    
    # Markdown'ı HTML'e çevir
    html = markdown.markdown(md_content, extensions=['tables', 'toc'])
    
    return html

def create_word_compatible_html(html_content, output_file):
    """Word'de açılabilir HTML formatında kaydet"""
    
    # Word için HTML template
    word_html = f"""
    <html xmlns:o='urn:schemas-microsoft-com:office:office'
          xmlns:w='urn:schemas-microsoft-com:office:word'
          xmlns='http://www.w3.org/TR/REC-html40'>
    <head>
        <meta charset="utf-8">
        <title>NDVI-TÜİK Analysis Results</title>
        <style>
            body {{
                font-family: 'Times New Roman', serif;
                font-size: 12pt;
                line-height: 1.5;
                margin: 1in;
            }}
            h1 {{
                font-size: 16pt;
                font-weight: bold;
                color: #1f4e79;
                border-bottom: 2px solid #1f4e79;
                padding-bottom: 5px;
            }}
            h2 {{
                font-size: 14pt;
                font-weight: bold;
                color: #2e5090;
                margin-top: 20px;
            }}
            h3 {{
                font-size: 13pt;
                font-weight: bold;
                color: #365f91;
            }}
            table {{
                border-collapse: collapse;
                width: 100%;
                margin: 10px 0;
            }}
            th, td {{
                border: 1px solid #ccc;
                padding: 8px;
                text-align: left;
            }}
            th {{
                background-color: #f2f2f2;
                font-weight: bold;
            }}
            .highlight {{
                background-color: #ffeb3b;
                font-weight: bold;
            }}
            .success {{
                color: #2e7d32;
                font-weight: bold;
            }}
            .warning {{
                color: #f57c00;
                font-weight: bold;
            }}
            .critical {{
                color: #c62828;
                font-weight: bold;
            }}
            .center {{
                text-align: center;
            }}
        </style>
    </head>
    <body>
        {html_content}
    </body>
    </html>
    """
    
    # Word dosyası olarak kaydet
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(word_html)
    
    print(f"✅ Word uyumlu HTML dosyası oluşturuldu: {output_file}")

def main():
    """Ana fonksiyon"""
    print("📄 Markdown to Word Converter Başlıyor...")
    
    # Dosya yolları
    md_file = Path("PAPER_ANALYSIS_RESULTS.md")
    html_file = Path("PAPER_ANALYSIS_RESULTS.html")
    
    if not md_file.exists():
        print(f"❌ Markdown dosyası bulunamadı: {md_file}")
        return
    
    try:
        # Markdown'ı HTML'e çevir
        html_content = markdown_to_html(md_file)
        
        # Word uyumlu HTML oluştur
        create_word_compatible_html(html_content, html_file)
        
        print(f"""
✅ DÖNÜŞTÜRME TAMAMLANDI!

📁 Oluşturulan dosya: {html_file}

📝 Kullanım talimatları:
1. {html_file} dosyasını çift tıklayarak açın
2. Web tarayıcısında açılacak
3. Ctrl+A ile tümünü seçin
4. Ctrl+C ile kopyalayın
5. Word'de yeni belge açın
6. Ctrl+V ile yapıştırın
7. Word formatında kaydedin

Alternatif olarak:
- HTML dosyasını sağ tık → "Birlikte aç" → Microsoft Word
        """)
        
    except Exception as e:
        print(f"❌ Hata oluştu: {e}")

if __name__ == "__main__":
    main()