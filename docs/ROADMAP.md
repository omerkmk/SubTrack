# SubTrack yol haritası

## Güncel durum
- **Sprint 0 bitti:** kararlar alındı; uygulama `AppCoordinator` ile boş Özet ekranında açılıyor.
- **PR review:** her dal PR'dan önce `pr-review` skill'i ile denetlenir, raporu `review/` altına yazılır.
- **Sıradaki iş:** Sprint 1, örnek veriyle Özet listesi.

## Ürün
SubTrack, aboneliklerine ayda kaç TL ödediğini gösterir ve para çekilmeden önce haber verir.

**Kim için?** Türkiye'de yaşayan, birkaç aboneliği olan ve bazılarını dolar ya da euro ile ödeyen kişi.

**İlk sürümde yok:** değişken tutarlı faturalar, banka/kart bağlantısı, uygulamadan abonelik iptali,
hesap ve eşitleme, kategori, iPad, widget, İngilizce.

## Ekranlar
Alt sekmeler: Özet ve Ayarlar.

| Ekran | İçerik | Yapım |
|---|---|---|
| Özet | Bu ayın toplamı, en yakın ödeme üstte olacak şekilde bütün abonelikler, boş hali | Programatik |
| Ekle / Düzenle | Tek form: ad, tutar, para birimi, periyot, deneme, tarih. Eklerken hazır şablonlar | Programatik |
| Detay | Tam tarih, yıllık toplam, hatırlatma günü; düzenle ve sil | Programatik |
| Ayarlar | Bildirimler, hatırlatma günü (1, 3 ya da 7) | Programatik |
| Onboarding | 3 sayfa, sonuncuda bildirim izni | Storyboard |

## Veri kuralları
- Saklanan: kimlik, ad, tutar (`Decimal`), para birimi, periyot, girilen ödeme tarihi, deneme bilgisi.
- Hesaplanan, saklanmayan: sonraki ödeme, kalan gün, TL karşılığı, aylık ve yıllık toplam.
- Ödeme günü geçince sonraki ödeme kendiliğinden ilerler. Girilen tarih değişmez, hesap hep ondan yapılır.
- Deneme bitince kayıt normal aboneliğe döner.
- "Bu ay toplam", ayın ödenen ve ödenecek tutarlarının hepsidir.
- Hatırlatma günü tektir, bütün aboneliklere uygulanır.
- Şablon fiyat doldurmaz, tutarı kullanıcı yazar.
- Silme onay ister ve gerçek aboneliğin iptal edilmediğini söyler.

## Coordinator'lar
- `AppCoordinator`: onboarding ya da ana ekranı seçer, sekmeleri kurar.
- `SummaryCoordinator`: Özet, Detay, Ekle ve Düzenle arasındaki geçişler.
- `SettingsCoordinator`: Ayarlar.
- `OnboardingCoordinator`: onboarding sayfaları.

## Sprintler
Takvim tarihi yok: bir sprint bitince sıradaki başlar. Her sprintte test yazılır.
Sprint uzamaya başlarsa kapsam küçülür.

| Sprint | Kullanıcı ne yapabiliyor? | Kapsam |
|---|---|---|
| 0 | (iskelet) | Coordinator ile açılan boş Özet ekranı |
| 1 | Aboneliklerini listede görüyor | Örnek veriyle Özet listesi, sıralama, kalan gün, boş hali |
| 2 | Abonelik ekliyor, detayını görüyor, siliyor | Ekle formu ve doğrulama, Detay, silme onayı |
| 3 | Kapatıp açınca verileri duruyor, düzenleyebiliyor | Kalıcı kayıt, Düzenle, tarihin kendiliğinden ilerlemesi |
| 4 | Dolar ve euroyu TL olarak görüyor | Kur servisi, internet yokken son kur |
| 5 | Aylık ve yıllık toplamını görüyor | Toplam hesapları, görsel tasarımın son hali |
| 6 | Ödemeden önce hatırlatma alıyor | Yerel bildirimler, Ayarlar ekranı |
| 7 | TestFlight'tan indirip kullanıyor | Onboarding, hazır şablonlar, yayın hazırlığı |

## Açık kararlar
| Karar | En geç |
|---|---|
| Kalıcı kayıt: Core Data, SwiftData ya da dosya | Sprint 3 başı |
| Kur servisi: Frankfurter hâlâ uygun mu? | Sprint 4 başı |
| Apple Developer üyeliği ve App Store adı | Sprint 7 başı |
| Gelir modeli | App Store yayını öncesi |

## Backlog
- Kategori ve kategoriye göre harcama
- Her abonelik için ayrı hatırlatma günü
- Değişken tutarlı faturalar
- Widget, İngilizce, hesap ve eşitleme
