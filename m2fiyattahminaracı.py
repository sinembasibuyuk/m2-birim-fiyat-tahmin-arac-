import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
import datetime as dt
import os
import time

# Türkçe Ay İsimlerini Sayıya Çeviren Sözlük
AY_CEVIRICI = {
    'ocak': 1, 'şubat': 2, 'mart': 3, 'nisan': 4, 'mayıs': 5, 'haziran': 6,
    'temmuz': 7, 'ağustos': 8, 'eylül': 9, 'ekim': 10, 'kasım': 11, 'aralık': 12
}

def tarih_olustur(sutun_adi):
    try:
        parcalar = str(sutun_adi).lower().split()
        if len(parcalar) == 2:
            ay = AY_CEVIRICI.get(parcalar[0])
            yil = int(parcalar[1])
            return dt.datetime(yil, ay, 1)
        return None
    except:
        return None

def uygulama_baslat():
    # PROGRAM GİRİŞ MESAJI
    print("\n" + "="*60)
    print("  M2 BİRİM FİYATINA GÖRE KONUT FİYAT TAHMİN ARACINA HOŞGELDİNİZ")
    print("="*60)
    time.sleep(1) # Kullanıcının okuması için kısa bir bekleme

    while True:
        try:
            # 1. İşlem Tipi Seçimi
            print("\n>>> ADIM 1: İşlem Türünü Belirleyin")
            islem = input("1 - Kiralık Konut Analizi\n2 - Satılık Konut Analizi\nSeçiminiz (Çıkış için 'q'): ").lower()
            
            if islem == 'q': 
                break

            dosya = "kiralik.xlsx" if islem == "1" else "satilik.xlsx"
            
            # 2. Oda Sayısı ve Dosya Kontrolü
            print("\n>>> ADIM 2: Oda Sayısı Girişi")
            oda = input("Lütfen Oda Sayısını Giriniz (Örn: 1+1, 2+1, 3+1, 4+1): ")
            
            if not os.path.exists(dosya):
                print(f"\n[!] HATA: '{dosya}' dosyası bulunamadı. Lütfen dosyanın kodla aynı klasörde olduğundan emin olun.")
                continue

            # Excel Okuma
            df = pd.read_excel(dosya, sheet_name=oda)

            # 3. Mahalle Seçimi
            mahalleler = df.iloc[:, 0].dropna().tolist()
            print("\n>>> ADIM 3: Mahalle Seçimi")
            for i, m in enumerate(mahalleler, 1):
                print(f"{i}- {m}")
            
            m_no = int(input("Hesaplama yapılacak mahalle numarası: "))
            secilen_m = mahalleler[m_no-1]

            # 4. Veri Analizi ve Hazırlama
            # C sütunundan (index 2) BI sütununa kadar olan verileri alıyoruz
            mahalle_verileri = df.iloc[m_no-1, 2:]
            
            analiz_listesi = []
            for tarih_metni, fiyat in mahalle_verileri.items():
                tarih_obj = tarih_olustur(tarih_metni)
                if tarih_obj and pd.notnull(fiyat):
                    analiz_listesi.append({'Tarih': tarih_obj.toordinal(), 'Fiyat': fiyat})

            if len(analiz_listesi) < 2:
                print("\n Bu mahalle için belirttiğiniz oda sayısına göre tahmin yapılabilecek yeterli veri bulunamamaktadır.Lütfen aynı işlemi farklı oda sayısına göre yada farklı bir mahalle için sorgulama yapınız.")
                continue

            df_final = pd.DataFrame(analiz_listesi)
            
            # 5. Model Eğitimi (Lineer Regresyon)
            X = df_final[['Tarih']].values
            y = df_final['Fiyat'].values
            model = LinearRegression().fit(X, y)

            # 6. Kullanıcıdan Tahmin Bilgilerini Alma
            print("\n>>> ADIM 4: Tahmin ve Metrekare Bilgisi")
            tarih_giris = input("Hangi ay için tahmin yapılsın? (Örn: 01.2026): ")
            m2_bilgi = float(input("Gayrimenkul kaç metrekare?: "))

            # Tahmin Hesaplama
            ay, yil = map(int, tarih_giris.split('.'))
            hedef_tarih = dt.datetime(yil, ay, 1)
            tahmin_m2 = max(0, model.predict([[hedef_tarih.toordinal()]])[0])

            # SONUÇ EKRANI
            print("\n" + "#"*50)
            print(f"       HESAPLAMA SONUÇLARI ({secilen_m})")
            print("#"*50)
            print(f"Hedef Zaman        : {tarih_giris}")
            print(f"Tahmini m² Fiyatı  : {tahmin_m2:,.2f} TL")
            print(f"Daire Toplam Fiyatı: {(tahmin_m2 * m2_bilgi):,.2f} TL")
            print("#"*50)

        except Exception as e:
            print(f"\n[!] Beklenmedik bir hata oluştu: {e}")

        # Yeniden Sorgulama Kontrolü
        devam = input("\nYeniden hesaplama yapmak ister misiniz? (E/H): ").lower()
        if devam != 'e':
            print("\n" + "="*60)
            print("  Bizi tercih ettiğiniz için teşekkürler. İyi günler dileriz!")
            print("="*60)
            time.sleep(2)
            break

if __name__ == "__main__":
    uygulama_baslat()
