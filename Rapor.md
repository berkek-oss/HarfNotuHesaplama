# Harf Notu Hesaplama Uygulaması - Süreç Raporu


# 1. Problem ve Kullanıcı

Üniversitelerde öğrencilerin dönem sonunda aldıkları vize ve final notlarından ortalama ve harf notu hesaplama işlemi genellikle manuel olarak yapılmaktadır. Bu işlem özellikle çok sayıda öğrencinin bulunduğu durumlarda zaman kaybına ve hesaplama hatalarına sebep olabilir.

Bu proje, öğrencilerin not hesaplama sürecini otomatikleştirmek amacıyla geliştirilmiştir.

Uygulamanın hedef kullanıcısı öğretmenler, öğrenciler veya küçük öğrenci gruplarıdır. Kullanıcı program üzerinden öğrenci bilgilerini girerek otomatik şekilde ortalama ve harf notu sonucuna ulaşabilir.


# 2. Tasarım ve Algoritma

Programın çalışma akışı:

1. Program başlatılır.
2. Kullanıcıya menü seçenekleri gösterilir.
3. Kullanıcı işlem seçer.
4. Öğrenci bilgileri alınır.
5. Not değerleri kontrol edilir.
6. Ortalama hesaplanır.
7. Harf notu belirlenir.
8. Sonuç ekrana yazdırılır.
9. İstenirse sonuçlar metin dosyasına kaydedilir.


Sözde kod:
Başla

Menüyü göster

Eğer seçim 1 ise:
Öğrenci bilgilerini al
Listeye ekle

Eğer seçim 2 ise:
Öğrencileri listele

Eğer seçim 3 ise:
Ortalama hesapla
Harf notunu belirle

Eğer seçim 4 ise:
Sonuçları dosyaya kaydet

Eğer seçim 5 ise:
Programı kapat

Bitir


# 3. Yapay Zeka ile Çalışma Süreci

Proje geliştirme sırasında yapay zeka bir yardımcı geliştirici olarak kullanılmıştır.

Kullanım alanları:

- Python kod yapısının oluşturulması
- Fonksiyonların planlanması
- Hata mesajlarının analiz edilmesi
- Kodun açıklanması
- Dokümantasyon hazırlanması

YZ tarafından verilen kodlar doğrudan kullanılmadan önce test edilmiş ve gerekli düzenlemeler yapılmıştır.

Geliştirme sırasında karşılaşılan önemli hatalardan biri fonksiyonların yanlış girinti nedeniyle başka fonksiyonların içine yazılmasıdır. Python hata mesajları incelenerek fonksiyonların doğru seviyeye taşınması sağlanmıştır.


# 4. Test ve Hata Ayıklama

Uygulama geliştirme sürecinde farklı test senaryoları uygulanmıştır.


| Test | Girdi | Beklenen Sonuç | Gerçek Sonuç |
|---|---|---|---|
|1|Ahmet, 80, 90|BA harf notu|BA harf notu|
|2|Mehmet, 50, 50|DC harf notu|DC harf notu|
|3|Boş öğrenci adı|Uyarı mesajı|Uyarı mesajı|
|4|120 not girişi|Hata mesajı|Hata mesajı|
|5|Harf şeklinde not girişi|Sayı giriniz uyarısı|Sayı giriniz uyarısı|


En zor hata, Python'daki girinti kuralları nedeniyle fonksiyonların yanlış konumlandırılması olmuştur. Hata mesajları incelenerek problem çözülmüştür.


# 5. Yansıtma
# 5. Değerlendirme

Bu proje aracılığıyla, temel Python programlama kavramlarına dair anlayışımı geliştirdim. Fonksiyonlar, koşullu ifadeler, döngüler, listeler, sözlükler ve dosya işlemleri konularında pratik deneyim kazandım.

Geliştirme süreci boyunca, yapay zekânın programlama konusunda özellikle program yapılarının tasarlanması, hata mesajlarının anlaşılması ve kodun iyileştirilmesi aşamalarında faydalı bir yardımcı olabileceğini öğrendim. Ancak, yapay zekâ tarafından üretilen çözümlerin, test edilmeden ve mantığı kavranmadan kullanılmaması gerektiğini de fark ettim. Önerilen her çözümün gözden geçirilmesi, gerektiğinde düzenlenmesi ve asıl uygulama üzerinde test edilmesi gerekiyordu.

Yapay zekâ desteği olmasaydı da programın temel mantığını oluşturabilirdim; ancak hataları ayıklamak ve kod yapısını düzenlemek çok daha fazla zamanımı alırdı. Yapay zekâyı bir geliştirme asistanı olarak kullanmak, sorunları daha hızlı çözmeme ve programlamaya dair farklı yaklaşımları kavramama yardımcı oldu.

Bu projeden çıkardığım en önemli derslerden biri, sorunları bağımsız bir şekilde nasıl ayıklayacağımı yani hata gidermeyi öğrenmekti. Örneğin, Python'da girinti hataları ve fonksiyon yerleşimiyle ilgili sorunlarla karşılaştım. Hata mesajlarını analiz edip kod yapısını düzelterek problem çözme becerilerimi geliştirdim.

Genel olarak bu proje, Python programlama konusundaki öz güvenimi artırdı ve otomasyonun tekrarlayan görevleri nasıl basitleştirebileceğini gösterdi. Bu projede edindiğim beceriler; veri analizi, yazılım geliştirme ve finansal teknoloji projeleri gibi gelecekteki pek çok alanda kullanılabilir.