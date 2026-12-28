---
branch: docs/sprint-0-kapanis
base: e31c2bf6bd3515b03375a2439e1b6459f9211331
commit: 9588ece54d2ae6944db5600f873f54044f300c3d
verdict: approved
---

# PR review: sprint-0-kapanis

## Özet

Dal, yol haritasının "Güncel durum" bölümünü Sprint 0 bitmiş olacak şekilde güncelliyor ve PR review kuralını ekliyor. Uygulama kodu değişmiyor.
Yazılanlar kodla karşılaştırıldı ve uyuşuyor; uygulama bu turda çalıştırılmadı, testler de yalnız belge değiştiği için koşulmadı.
Engelleyen bulgu yok. Sprint 0 kapanırken açık kalan iki iş not edildi (B1, B2).

## Checklist

`[x]` geçti ya da bu PR'da konusu yok (`N/A: neden`). `[ ]` kaldı, Bulgular'da karşılığı var.
Önemli bölümünde tek bir `[ ]` varsa PR onaylanmaz.

### Önemli

- [x] **O1** Uygulama ve testler derleniyor — N/A: yalnız belge değişti
- [x] **O2** Birim testler geçiyor — N/A: yalnız belge değişti
- [x] **O3** ViewModel'e eklenen her kuralın testi var — N/A: dalda yalnız `docs/ROADMAP.md` değişti, Swift değişikliği yok
- [x] **O4** Mantık doğru: koşullar, boş liste, sıfır, son eleman, tekrar çağrılma — N/A: dalda yalnız `docs/ROADMAP.md` değişti, Swift değişikliği yok
- [x] **O5** Para baştan sona `Decimal`; `Double`'dan ya da ondalıklı literalden üretilmiyor; kullanıcı girişi (`9,99`, `9.99`, `1.234,56`) sessizce yanlış okunmuyor — N/A: dalda yalnız `docs/ROADMAP.md` değişti, Swift değişikliği yok
- [x] **O6** Katman sırası korunuyor: ViewController → ViewModel → Repository → Service / Storage; ViewModel UIKit kullanmıyor — N/A: dalda yalnız `docs/ROADMAP.md` değişti, Swift değişikliği yok
- [x] **O7** Ekran başka ekranı açmıyor, olayı bildiriyor; geçişi Coordinator yapıyor — N/A: dalda yalnız `docs/ROADMAP.md` değişti, Swift değişikliği yok
- [x] **O8** Bağımlılıklar protokol tipinde ve `init` ile geliyor; singleton yok — N/A: dalda yalnız `docs/ROADMAP.md` değişti, Swift değişikliği yok
- [x] **O9** Retain cycle yok: saklanan closure'larda `[weak self]`, `weak var delegate`; Coordinator'lar gerektiği sürece tutuluyor — N/A: dalda yalnız `docs/ROADMAP.md` değişti, Swift değişikliği yok
- [x] **O10** Arayüz yalnızca main thread'de güncelleniyor — N/A: dalda yalnız `docs/ROADMAP.md` değişti, Swift değişikliği yok
- [x] **O11** Çökme riski yok: çalışma anı verisinde `!`, `try!`, `as!`, sınır dışı indeks — N/A: dalda yalnız `docs/ROADMAP.md` değişti, Swift değişikliği yok
- [x] **O12** `docs/ROADMAP.md` "Veri kuralları"na uyuyor: hesaplanan değer saklanmıyor, sonraki tarih hep girilen ilk tarihten hesaplanıyor, silme onay istiyor — N/A: veri kodu yok; `docs/ROADMAP.md` "Veri kuralları" bölümü de diff'te değişmedi
- [x] **O13** Hata yutulmuyor: kayıt, ağ ve HTTP durum kodu hataları ele alınıyor, kullanıcı görüyor — N/A: dalda yalnız `docs/ROADMAP.md` değişti, Swift değişikliği yok
- [x] **O14** Commit'lerde ve log'larda anahtar, token ya da kişisel veri yok — Diff'te `token`, `secret`, `password`, `api key`, `@` ve yerel ev dizini yolu arandı, eşleşme yok
- [x] **O15** Onaysız 3. parti kütüphane yok — N/A: yalnız belge değişti; `project.pbxproj` değişmedi

### Normal

- [x] **N1** Testler davranışı ve hata yollarını sınıyor; bekleme (`sleep`) ve testler arası ortak durum yok — N/A: dalda yalnız `docs/ROADMAP.md` değişti, Swift değişikliği yok
- [x] **N2** Tanımlanan her bildirim closure'ı ya da delegate gerçekten bağlanmış — N/A: dalda yalnız `docs/ROADMAP.md` değişti, Swift değişikliği yok
- [x] **N3** ViewModel durumu `private(set)` ve tek yerden değişiyor — N/A: dalda yalnız `docs/ROADMAP.md` değişti, Swift değişikliği yok
- [x] **N4** Hücre yeniden kullanılınca eski içerik ve süren iş kalmıyor — N/A: dalda yalnız `docs/ROADMAP.md` değişti, Swift değişikliği yok
- [x] **N5** Ekran kapanınca gereksiz kalan `Task` iptal ediliyor — N/A: dalda yalnız `docs/ROADMAP.md` değişti, Swift değişikliği yok
- [x] **N6** Tarih ve "bugün" testte sabitlenebiliyor; takvim ve saat dilimi bilinçli seçilmiş — N/A: dalda yalnız `docs/ROADMAP.md` değişti, Swift değişikliği yok
- [x] **N7** Tutar ve tarih, formatter ile kullanıcının yerel biçiminde gösteriliyor — N/A: dalda yalnız `docs/ROADMAP.md` değişti, Swift değişikliği yok
- [x] **N8** Boş, yükleniyor ve hata halleri ekranda var — N/A: dalda yalnız `docs/ROADMAP.md` değişti, Swift değişikliği yok
- [x] **N9** Auto Layout: safe area, küçük ekran ve uzun metin bozulmuyor; kısıt çakışması yok — N/A: dalda yalnız `docs/ROADMAP.md` değişti, Swift değişikliği yok
- [x] **N10** Dynamic Type, VoiceOver ve koyu mod çalışıyor — N/A: dalda yalnız `docs/ROADMAP.md` değişti, Swift değişikliği yok
- [x] **N11** Bildirimler: izin reddi ele alınıyor, düzenleme ve silmede eski istek iptal ediliyor, 64 bekleyen istek sınırı gözetiliyor — N/A: dalda yalnız `docs/ROADMAP.md` değişti, Swift değişikliği yok
- [x] **N12** `project.pbxproj`, `Info.plist` ve gizlilik bildirimi (`PrivacyInfo.xcprivacy`) değişiklikleri bilinçli ve birbiriyle tutarlı — N/A: `project.pbxproj` ve `Info.plist` değişmedi, gizlilik bildirimi eklenmedi
- [x] **N13** Kullanılmayan kod, property ya da Xcode şablon kalıntısı eklenmemiş — N/A: dalda yalnız `docs/ROADMAP.md` değişti, Swift değişikliği yok
- [x] **N14** PR tek iş yapıyor ve sprint kapsamında; gerekiyorsa ROADMAP güncel — Tek dosya, tek iş: `docs/ROADMAP.md:4-6`. İskelet iddiası kodla uyuşuyor: `SceneDelegate.swift:19-21` → `AppCoordinator.swift:19-27` → `SummaryCoordinator.swift:17-20`; sıradaki iş, Sprint 1 satırıyla aynı. Kapanışla ilgili notlar: B1, B2
- [x] **N15** Commit'ler Conventional Commits; commit metinlerinde Claude atıf satırı yok — `9588ece` tek commit, `docs:` ile başlıyor; `git log --format=%B` çıktısında atıf satırı yok

### Not Important

- [x] **K1** İsimler anlaşılır ve tutarlı — Belgedeki adlar gerçek adlarla aynı: `AppCoordinator`, `pr-review`, `review/` (`docs/ROADMAP.md:4-5`)
- [x] **K2** Dosyalar doğru klasörde (`App/`, `Features/<Özellik>/`) — N/A: yeni dosya yok, yalnız `docs/ROADMAP.md` değişti
- [x] **K3** Satır sonu boşluğu ve fazladan boş satır yok — `git diff --check e31c2bf...HEAD` çıktısı boş
- [x] **K4** Yorumlar güncel ve "neden"i anlatıyor — N/A: kod yorumu değişmedi

## Bulgular

### B1 · N14 · `docs/ROADMAP.md:4-5`
- **Sorun:** PR #4'ün review raporundaki B1-B5 bulguları açık duruyor, yol haritasında izi yok (önceden var). `CLAUDE.md` "Bitti tanımı" ise review yorumlarının kapanmasını istiyor.
- **Senaryo:** `b98ba2a`'dan bu yana skill ve `.claude/settings.json` değişmedi. Yeni sohbet yalnız yol haritasını okuyup "Sprint 0 bitti" görür; terminal aracının kapıyı atlaması gibi boşluklar unutulur.
- **Öneri:** Her bulgu için karar ver: düzeltilecekse Backlog'a tek satır ekle, kabul edildiyse bunu yaz.

### B2 · N14 · `docs/ROADMAP.md:4`
- **Sorun:** Aynı dosyanın "Sprintler" bölümü "Her sprintte test yazılır" diyor; Sprint 0'da tek birim testi içi boş Xcode şablonu (`SubTrackTests.swift:13`, önceden var).
- **Senaryo:** Test komutu bugün başarılı görünür ama hiçbir davranışı sınamaz; Sprint 1'e "testler geçiyor" sanılarak başlanabilir. İskelette ViewModel olmadığı için `CLAUDE.md`'deki test kuralı ihlal edilmiyor.
- **Öneri:** Sprint 0'ın testsiz kapandığını kısaca yaz ya da kuralı Sprint 1'den başlat; şablon testi Sprint 1'in ilk gerçek testiyle değiştir.
