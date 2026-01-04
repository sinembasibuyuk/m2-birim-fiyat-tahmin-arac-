# Konut Fiyat Tahmin Aracı (Lineer Regresyon)

Basit ve terminal tabanlı bir Python uygulamasıyla mahalle bazlı aylık metrekare (m²) fiyat verilerinden tahmin yapan araç.

Gereksinimler
- Python 3.8+
- pandas, numpy, scikit-learn, openpyxl

Kurulum
1. Depoyu klonlayın ve dizine girin:
   git clone https://github.com/sinembasibuyuk/m2-birim-fiyat-tahmin-arac-.git
   cd m2-birim-fiyat-tahmin-arac-
2. Gerekli paketleri yükleyin:
   pip install pandas numpy scikit-learn openpyxl

Veri formatı
- Excel dosyası: `kiralik.xlsx` veya `satilik.xlsx`
- Her sheet (sayfa) bir oda tipini gösterir (örn. `4+1`).
- İlk sütun mahalle adıdır. C ve sonrası sütunlar aylardır (örn. `Ocak 2021`) ve hücrelerde o ayın m² fiyatı bulunur.
- Uygulama terminalde tarih girişi olarak `MM.YYYY` (ör. `01.2026`) bekler.

Çalıştırma
python m2fiyattahminaracı.py

Notlar
- Excel dosyasını script ile aynı klasöre koyun.
- Eğer Excel hücreleri toplam fiyat içeriyorsa, birim fiyata dönüştürmek için ayrı metrekare bilgisi gerekir.
- Hata veya eksik veri durumlarında program uygun uyarı verecektir.

Dosya
- m2fiyattahminaracı.py — ana çalışma dosyası (terminal etkileşimli).
