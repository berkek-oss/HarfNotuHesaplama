# YZ Çalışma Günlüğü (PROMPTLAR)

## Kullanılan Yapay Zeka Aracı

ChatGPT kullanılmıştır.

Kullanım amacı:
- Python kodu geliştirme
- Hata ayıklama
- Kod yapısını düzenleme
- Fonksiyonların açıklanması
- Proje dokümantasyonu hazırlama

---

# Prompt 1

## Kullanılan Prompt:

Python ile öğrenci not girişi ve harf notu hesaplama yapan bir komut satırı uygulaması geliştirmek istiyorum. Menü yapısı olan temel bir program oluştur.

## YZ Yanıtı Değerlendirmesi:

YZ tarafından önerilen menü yapısı kabul edildi. Ancak kodun daha anlaşılır olması için fonksiyonlara ayrılması istendi.

## Yapılan Değişiklik:

Program:
- öğrenci ekleme
- listeleme
- hesaplama
- dosyaya kaydetme

bölümlerine ayrıldı.

---

# Prompt 2

## Kullanılan Prompt:

Python'da kullanıcıdan alınan not değerlerini kontrol eden ve hatalı girişlerde programın kapanmasını engelleyen bir fonksiyon oluştur.

## YZ Yanıtı Değerlendirmesi:

Önerilen doğrulama sistemi kabul edildi.

## Yapılan Değişiklik:

Notların:
- sayı olması
- 0-100 arasında olması

kontrol edildi.

---

# Prompt 3

## Kullanılan Prompt:

Python'da vize ve final notuna göre ortalama hesaplayan ve AA, BA, BB gibi harf notu döndüren fonksiyon yaz.

## YZ Yanıtı Değerlendirmesi:

Kod önerisi kabul edildi.

## Yapılan Değişiklik:

Harf notu aralıkları uygulamanın ihtiyacına göre düzenlendi.

---

# Prompt 4

## Kullanılan Prompt:

Python programında liste içerisinde bulunan öğrenci bilgilerini ekrana düzenli şekilde yazdıran fonksiyon oluştur.

## YZ Yanıtı Değerlendirmesi:

Önerilen döngü yapısı kabul edildi.

## Yapılan Değişiklik:

Çıktının daha okunabilir olması için başlıklar ve ayraçlar eklendi.

---

# Prompt 5

## Kullanılan Prompt:

Python programındaki sonuçları bir metin dosyasına kaydetmek için dosya yazma işlemi ekle.

## YZ Yanıtı Değerlendirmesi:

Önerilen dosya yazma yöntemi kabul edildi.

## Yapılan Değişiklik:

Sonuçların öğrenci adı, notlar, ortalama ve harf notu şeklinde kaydedilmesi sağlandı.

---

# YZ Tarafından Üretilen Hatanın Yakalanması

Geliştirme sırasında YZ önerisi ile oluşturulan bazı kodlarda fonksiyonların yanlış girintilenmesi nedeniyle Python hata verdi.

Örneğin bazı fonksiyonlar yanlışlıkla başka fonksiyonların içine yerleştirildi ve program fonksiyonu bulamadı.

Hata mesajları incelenerek fonksiyonların doğru seviyeye taşınması ve girinti düzenlerinin düzeltilmesi sağlandı.

Bu süreçte YZ çıktılarının doğrudan kullanılmadan önce test edilmesi gerektiği görüldü.