## Özet

ÖZET YAZ: PR ne yapıyor, genel durum ne? (2-3 cümle)

## Checklist

`[x]` geçti ya da bu PR'da konusu yok (`N/A: neden`). `[ ]` kaldı, Bulgular'da karşılığı var.
Önemli bölümünde tek bir `[ ]` varsa PR onaylanmaz.

### Önemli

- [ ] **O1** Uygulama ve testler derleniyor — KANIT YAZ
- [ ] **O2** Birim testler geçiyor — KANIT YAZ
- [ ] **O3** ViewModel'e eklenen her kuralın testi var — KANIT YAZ
- [ ] **O4** Mantık doğru: koşullar, boş liste, sıfır, son eleman, tekrar çağrılma — KANIT YAZ
- [ ] **O5** Para baştan sona `Decimal`; `Double`'dan ya da ondalıklı literalden üretilmiyor; kullanıcı girişi (`9,99`, `9.99`, `1.234,56`) sessizce yanlış okunmuyor — KANIT YAZ
- [ ] **O6** Katman sırası korunuyor: ViewController → ViewModel → Repository → Service / Storage; ViewModel UIKit kullanmıyor — KANIT YAZ
- [ ] **O7** Ekran başka ekranı açmıyor, olayı bildiriyor; geçişi Coordinator yapıyor — KANIT YAZ
- [ ] **O8** Bağımlılıklar protokol tipinde ve `init` ile geliyor; singleton yok — KANIT YAZ
- [ ] **O9** Retain cycle yok: saklanan closure'larda `[weak self]`, `weak var delegate`; Coordinator'lar gerektiği sürece tutuluyor — KANIT YAZ
- [ ] **O10** Arayüz yalnızca main thread'de güncelleniyor — KANIT YAZ
- [ ] **O11** Çökme riski yok: çalışma anı verisinde `!`, `try!`, `as!`, sınır dışı indeks — KANIT YAZ
- [ ] **O12** `docs/ROADMAP.md` "Veri kuralları"na uyuyor: hesaplanan değer saklanmıyor, sonraki tarih hep girilen ilk tarihten hesaplanıyor, silme onay istiyor — KANIT YAZ
- [ ] **O13** Hata yutulmuyor: kayıt, ağ ve HTTP durum kodu hataları ele alınıyor, kullanıcı görüyor — KANIT YAZ
- [ ] **O14** Commit'lerde ve log'larda anahtar, token ya da kişisel veri yok — KANIT YAZ
- [ ] **O15** Onaysız 3. parti kütüphane yok — KANIT YAZ

### Normal

- [ ] **N1** Testler davranışı ve hata yollarını sınıyor; bekleme (`sleep`) ve testler arası ortak durum yok — KANIT YAZ
- [ ] **N2** Tanımlanan her bildirim closure'ı ya da delegate gerçekten bağlanmış — KANIT YAZ
- [ ] **N3** ViewModel durumu `private(set)` ve tek yerden değişiyor — KANIT YAZ
- [ ] **N4** Hücre yeniden kullanılınca eski içerik ve süren iş kalmıyor — KANIT YAZ
- [ ] **N5** Ekran kapanınca gereksiz kalan `Task` iptal ediliyor — KANIT YAZ
- [ ] **N6** Tarih ve "bugün" testte sabitlenebiliyor; takvim ve saat dilimi bilinçli seçilmiş — KANIT YAZ
- [ ] **N7** Tutar ve tarih, formatter ile kullanıcının yerel biçiminde gösteriliyor — KANIT YAZ
- [ ] **N8** Boş, yükleniyor ve hata halleri ekranda var — KANIT YAZ
- [ ] **N9** Auto Layout: safe area, küçük ekran ve uzun metin bozulmuyor; kısıt çakışması yok — KANIT YAZ
- [ ] **N10** Dynamic Type, VoiceOver ve koyu mod çalışıyor — KANIT YAZ
- [ ] **N11** Bildirimler: izin reddi ele alınıyor, düzenleme ve silmede eski istek iptal ediliyor, 64 bekleyen istek sınırı gözetiliyor — KANIT YAZ
- [ ] **N12** `project.pbxproj`, `Info.plist` ve gizlilik bildirimi (`PrivacyInfo.xcprivacy`) değişiklikleri bilinçli ve birbiriyle tutarlı — KANIT YAZ
- [ ] **N13** Kullanılmayan kod, property ya da Xcode şablon kalıntısı eklenmemiş — KANIT YAZ
- [ ] **N14** PR tek iş yapıyor ve sprint kapsamında; gerekiyorsa ROADMAP güncel — KANIT YAZ
- [ ] **N15** Commit'ler Conventional Commits; commit metinlerinde Claude atıf satırı yok — KANIT YAZ

### Not Important

- [ ] **K1** İsimler anlaşılır ve tutarlı — KANIT YAZ
- [ ] **K2** Dosyalar doğru klasörde (`App/`, `Features/<Özellik>/`) — KANIT YAZ
- [ ] **K3** Satır sonu boşluğu ve fazladan boş satır yok — KANIT YAZ
- [ ] **K4** Yorumlar güncel ve "neden"i anlatıyor — KANIT YAZ

## Bulgular

BULGU YAZ
