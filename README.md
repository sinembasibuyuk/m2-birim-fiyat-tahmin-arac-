🏠 Konut Fiyat Tahmin Aracı (Linear Regression)
Bu Python uygulaması, geçmiş verilere dayalı olarak kiralık ve satılık konutların gelecekteki metrekare birim fiyatlarını tahmin etmek için geliştirilmiştir. Makine öğrenmesi (Lineer Regresyon) tekniklerini kullanarak belirli bir mahalle ve oda sayısı bazında analiz yapar.


🚀 Özellikler
Veri Analizi: Excel dosyalarından (kiralık.xlsx, satılık.xlsx) mahalle ve oda sayısı bazlı veri okuma.

Akıllı Tahmin: scikit-learn kütüphanesi ile Lineer Regresyon modeli kurarak gelecekteki fiyatları öngörme.

Esnek Kullanım: 1+1, 2+1, 3+1 gibi farklı konut tiplerine göre analiz yapabilme.

Kullanıcı Dostu Arayüz: Terminal üzerinden adım adım yönlendirmeli işlem süreci.

Özelleştirilebilir: Tarih verilerini otomatik olarak sayısal verilere dönüştüren zaman serisi işleme mekanizması.

🛠️ Kurulum
Projeyi yerel bilgisayarınızda çalıştırmak için şu adımları izleyin:

Depoyu klonlayın:
git clone https://github.com/kullaniciadi/proje-adi.git
cd proje-adi

Gerekli kütüphaneleri yükleyin:
pip install pandas numpy scikit-learn openpyxl

Excel dosyalarını hazırlayın: 
Proje dizininde kiralik.xlsx ve satilik.xlsx dosyalarının bulunduğundan ve sayfaların oda sayısına göre (örn: "2+1") isimlendirildiğinden emin olun. A Sütunu: Mahalle isimleri. C Sütunu ve Sonrası: Başlıkta tarih (Örn: "Ocak 2023") ve altında m² birim fiyatları.

📈 Kullanım
Uygulamayı başlatmak için terminale şu komutu yazın:
python main.py

İşlem Adımları:
Analiz türünü seçin (Kiralık/Satılık).
Oda sayısını girin (Örn: 2+1).
Listelenen mahallelerden analiz yapmak istediğiniz mahallenin numarasını seçin.
Tahmin istediğiniz tarihi (AA.YYYY) ve konutun toplam metrekaresini girin.


