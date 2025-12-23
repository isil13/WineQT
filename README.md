# Şarap Kalitesi Keşifsel Veri Analizi (EDA) 🍷

Bu depo, **Şarap Kalitesi (Wine Quality) Veri Seti** üzerinde gerçekleştirilen profesyonel bir Keşifsel Veri Analizi (EDA) sürecini içermektedir. Projenin temel amacı, kırmızı şarapların kimyasal özelliklerini incelemek ve şarap kalitesini belirleyen temel faktörleri Python kütüphaneleriyle ortaya çıkarmaktır.

## 📌 Proje Özeti
Bu çalışma, şarap özelliklerindeki gizli desenleri ve korelasyonları keşfetmek için Python'un veri bilimi araçlarını kullanır. Alkol oranı, uçucu asitlik ve pH seviyeleri gibi kritik değişkenler analiz edilerek, yüksek kaliteli bir şarabın "kimyasal profili" tanımlanmıştır.

## 📊 Veri Seti Bilgisi
Veri seti toplam **1143 örnek** ve **12 kimyasal özellik** içermektedir:
- **Giriş Değişkenleri:** Sabit asitlik, Uçucu asitlik, Sitrik asit, Kalıntı şeker, Klorürler, Serbest kükürt dioksit, Toplam kükürt dioksit, Yoğunluk, pH, Sülfatlar, Alkol.
- **Hedef Değişken:** Kalite (3 ile 8 arasında puan).

## 🚀 Temel Bulgular
Analiz sürecinde elde edilen en önemli çıkarımlar şunlardır:

1. **Alkolün Gücü:** Alkol içeriği, şarap kalitesi ile en güçlü pozitif korelasyona sahip değişkendir. Genellikle alkol oranı arttıkça kalite puanı da artmaktadır.
2. **Sirke Etkisi (Uçucu Asitlik):** Uçucu asitlik miktarı arttıkça şarabın kalitesi belirgin bir şekilde düşmektedir. Bu durum, yüksek asitliğin şaraba sirke benzeri bir tat vermesinden kaynaklanır.
3. **Tazelik Bileşenleri:** Sitrik asit ve sülfatlar, şarabın hem korunmasına hem de daha "taze" bir profil sergilemesine yardımcı olarak kaliteyi olumlu etkiler.
4. **Kimyasal Denge:** pH ve Yoğunluk değerlerinin normal dağılım göstermesi, veri setindeki şarapların dengeli bir yapıda üretildiğini doğrular.

## 🛠️ Kullanılan Teknolojiler
- **Python 3.x**
- **Pandas:** Veri manipülasyonu ve temizliği.
- **NumPy:** Sayısal hesaplamalar.
- **Seaborn & Matplotlib:** İleri seviye veri görselleştirme.

## 📂 Proje Yapısı
- `main.py`: Modüler analiz fonksiyonlarını içeren Python scripti.
- `WineQT.csv`: Analiz için kullanılan orijinal veri seti.
- `README.md`: Proje dokümantasyonu.

## 🔧 Kurulum ve Kullanım
1. Projeyi bilgisayarınıza indirin veya klonlayın:
   ```bash
   git clone
