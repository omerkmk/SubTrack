---
branch: chore/pr-review
base: 930704eb3d2914d80c0b6035b9d3c13831c6aacd
commit: b98ba2a2eadfc6f371a06e7d25729d36a2e236f6
verdict: approved
---

# PR review: pr-review

## Özet

Dal, PR öncesi denetim skill'ini ve review yapılmadan push/PR açılmasını engelleyen kapıyı ekliyor. Uygulama kodu değişmiyor.
Kapının ana akışı geçici bir klonda denendi ve çalıştı. Engelleyen bulgu yok; kapıda birkaç boşluk var (B1-B5).
Not: O2'de geçen tek test, içi boş Xcode şablonudur (`SubTrackTests.swift:13`); uygulamanın davranışını kanıtlamaz.

## Checklist

`[x]` geçti ya da bu PR'da konusu yok (`N/A: neden`). `[ ]` kaldı, Bulgular'da karşılığı var.
Önemli bölümünde tek bir `[ ]` varsa PR onaylanmaz.

### Önemli

- [x] **O1** Uygulama ve testler derleniyor — `** TEST SUCCEEDED **`
- [x] **O2** Birim testler geçiyor — `** TEST SUCCEEDED **` Test run with 1 test passed after 0.001 seconds.
- [x] **O3** ViewModel'e eklenen her kuralın testi var — N/A: ViewModel eklenmiyor
- [x] **O4** Mantık doğru: koşullar, boş liste, sıfır, son eleman, tekrar çağrılma — `pr_review.py` baştan sona okundu; geçici klonda denendi: raporsuz push/PR engellendi (`:572`), onaylı rapor geçti, kod değişince yeniden engellendi (`:188`), commit ile aynı satırdaki push engellendi (`:549`). Küçük boşluklar: B1, B2, B4, B5
- [x] **O5** Para baştan sona `Decimal`; `Double`'dan ya da ondalıklı literalden üretilmiyor; kullanıcı girişi (`9,99`, `9.99`, `1.234,56`) sessizce yanlış okunmuyor — N/A: uygulamada para kodu yok. `kurallar.md:18`'deki `Decimal` örnekleri Swift'te çalıştırıldı, yazılan sonuçlar doğru
- [x] **O6** Katman sırası korunuyor: ViewController → ViewModel → Repository → Service / Storage; ViewModel UIKit kullanmıyor — N/A: dalda Swift değişikliği yok (`git diff --stat 930704e...b98ba2a`)
- [x] **O7** Ekran başka ekranı açmıyor, olayı bildiriyor; geçişi Coordinator yapıyor — N/A: dalda Swift değişikliği yok (`git diff --stat 930704e...b98ba2a`)
- [x] **O8** Bağımlılıklar protokol tipinde ve `init` ile geliyor; singleton yok — N/A: dalda Swift değişikliği yok (`git diff --stat 930704e...b98ba2a`)
- [x] **O9** Retain cycle yok: saklanan closure'larda `[weak self]`, `weak var delegate`; Coordinator'lar gerektiği sürece tutuluyor — N/A: dalda Swift değişikliği yok (`git diff --stat 930704e...b98ba2a`)
- [x] **O10** Arayüz yalnızca main thread'de güncelleniyor — N/A: dalda Swift değişikliği yok (`git diff --stat 930704e...b98ba2a`)
- [x] **O11** Çökme riski yok: çalışma anı verisinde `!`, `try!`, `as!`, sınır dışı indeks — Swift değişmedi. Araçta hook hataları yakalanıyor: `pr_review.py:639-644`
- [x] **O12** `docs/ROADMAP.md` "Veri kuralları"na uyuyor: hesaplanan değer saklanmıyor, sonraki tarih hep girilen ilk tarihten hesaplanıyor, silme onay istiyor — N/A: veri kodu yok. `kurallar.md:25`'teki 31 Ocak örneği çalıştırıldı: 28 Mart ve 31 Mart çıktı
- [x] **O13** Hata yutulmuyor: kayıt, ağ ve HTTP durum kodu hataları ele alınıyor, kullanıcı görüyor — Yalnız araç kısmı: git hatası `pr_review.py:52`'de, kapı hatası `:642`'de ekrana yazılıyor; Claude durur, geliştirici durmaz (`:637`)
- [x] **O14** Commit'lerde ve log'larda anahtar, token ya da kişisel veri yok — Diff'te `token`, `secret`, `password`, `api key` ve e-posta arandı; yalnız kural metinleri çıktı (`checklist.md:25`, `kurallar.md:27`)
- [x] **O15** Onaysız 3. parti kütüphane yok — `pr_review.py:17-24` yalnız Python standart kütüphanesini kullanıyor; `project.pbxproj` değişmedi

### Normal

- [x] **N1** Testler davranışı ve hata yollarını sınıyor; bekleme (`sleep`) ve testler arası ortak durum yok — N/A: dal test eklemiyor ya da değiştirmiyor. Aracın kendi testi yok: B3
- [x] **N2** Tanımlanan her bildirim closure'ı ya da delegate gerçekten bağlanmış — N/A: dalda Swift değişikliği yok (`git diff --stat 930704e...b98ba2a`)
- [x] **N3** ViewModel durumu `private(set)` ve tek yerden değişiyor — N/A: dalda Swift değişikliği yok (`git diff --stat 930704e...b98ba2a`)
- [x] **N4** Hücre yeniden kullanılınca eski içerik ve süren iş kalmıyor — N/A: dalda Swift değişikliği yok (`git diff --stat 930704e...b98ba2a`)
- [x] **N5** Ekran kapanınca gereksiz kalan `Task` iptal ediliyor — N/A: dalda Swift değişikliği yok (`git diff --stat 930704e...b98ba2a`)
- [x] **N6** Tarih ve "bugün" testte sabitlenebiliyor; takvim ve saat dilimi bilinçli seçilmiş — N/A: dalda Swift değişikliği yok (`git diff --stat 930704e...b98ba2a`)
- [x] **N7** Tutar ve tarih, formatter ile kullanıcının yerel biçiminde gösteriliyor — N/A: dalda Swift değişikliği yok (`git diff --stat 930704e...b98ba2a`)
- [x] **N8** Boş, yükleniyor ve hata halleri ekranda var — N/A: dalda Swift değişikliği yok (`git diff --stat 930704e...b98ba2a`)
- [x] **N9** Auto Layout: safe area, küçük ekran ve uzun metin bozulmuyor; kısıt çakışması yok — N/A: dalda Swift değişikliği yok (`git diff --stat 930704e...b98ba2a`)
- [x] **N10** Dynamic Type, VoiceOver ve koyu mod çalışıyor — N/A: dalda Swift değişikliği yok (`git diff --stat 930704e...b98ba2a`)
- [x] **N11** Bildirimler: izin reddi ele alınıyor, düzenleme ve silmede eski istek iptal ediliyor, 64 bekleyen istek sınırı gözetiliyor — N/A: dalda Swift değişikliği yok (`git diff --stat 930704e...b98ba2a`)
- [x] **N12** `project.pbxproj`, `Info.plist` ve gizlilik bildirimi (`PrivacyInfo.xcprivacy`) değişiklikleri bilinçli ve birbiriyle tutarlı — N/A: `project.pbxproj`, `Info.plist` ve gizlilik bildirimi değişmedi
- [x] **N13** Kullanılmayan kod, property ya da Xcode şablon kalıntısı eklenmemiş — `pr_review.py` okundu; kullanılmayan fonksiyon ya da sabit görülmedi
- [ ] **N14** PR tek iş yapıyor ve sprint kapsamında; gerekiyorsa ROADMAP güncel — Tek iş yapıyor, ama `docs/ROADMAP.md` bu işi anmıyor ve güncel durumu eski: B6
- [x] **N15** Commit'ler Conventional Commits; commit metinlerinde Claude atıf satırı yok — `b98ba2a` tek commit, `chore:` ile başlıyor; `git log --format=%b` boş, atıf satırı yok

### Not Important

- [x] **K1** İsimler anlaşılır ve tutarlı — `pr_review.py` fonksiyon adları işi anlatıyor (`changed_files`, `push_refs`, `verdict_of`)
- [x] **K2** Dosyalar doğru klasörde (`App/`, `Features/<Özellik>/`) — Dosyalar `.claude/skills/pr-review/` ve `.claude/settings.json` altında; uygulama klasörlerine dokunulmamış
- [x] **K3** Satır sonu boşluğu ve fazladan boş satır yok — `git diff --check main...HEAD` çıktısı boş; `.claude/skills/pr-review` içinde satır sonu boşluğu aranıp bulunmadı
- [x] **K4** Yorumlar güncel ve "neden"i anlatıyor — Yorumlar nedeni anlatıyor: `pr_review.py:35`, `:301`, `:562`, `:642`

## Bulgular

### B1 · O4 · `.claude/settings.json:6`
- **Sorun:** Kapı yalnız `Bash` aracını ve adı `create_pull_request` içeren araçları dinliyor; Claude'un komut çalıştırabildiği başka araçlar kapsam dışı.
- **Senaryo:** Masaüstü uygulamasında Claude, terminal aracıyla (`mcp__terminal__run_in_terminal`) `gh pr create` çalıştırırsa hook hiç tetiklenmez ve PR review'suz açılır. Aynı yoldan `git push` yapılırsa: Emin değilim, o terminalde `CLAUDECODE` tanımlı değilse `pre-push` da Claude'u geliştirici sanıp yalnız uyarır.
- **Öneri:** Terminal aracını matcher'a ekle ve komut metnini `cmd_claude_hook` içinde o araç için de oku. Eklenmeyecekse bu sınırı `kurallar.md:57`'ye yaz.

### B2 · O4 · `pr_review.py:465` ve `pr_review.py:613`
- **Sorun:** `kurallar.md:56` "Claude `main`'e hiç push yapamaz" diyor, ama `main`'i silen push iki kapıdan da geçiyor.
- **Senaryo:** Geçici klonda `git push origin :main` ve `git push origin --delete main` claude-hook'tan `0` ile geçti; Claude ortamında `git push --dry-run origin :main` de `pre-push`'tan geçti. GitHub varsayılan dalın silinmesini reddeder, bu yüzden bugünkü risk düşük. Benzer biçimde `gh pr merge` de denetlenmiyor.
- **Öneri:** Hedef `main` ise silmeyi de engelle. Merge'ün kime ait olduğuna karar verip kurala yaz.

### B3 · N1 · `pr_review.py:406-517`
- **Sorun:** Kapının en karmaşık parçası olan komut ayrıştırıcısının testi yok.
- **Senaryo:** Bugün `nice gh pr create --fill` ve `timeout -s KILL 60 git push` tanınmıyor. Push'u `pre-push` yine yakalar, PR açmanın ikinci kapısı yok. İleride bir düzeltme daha sık kullanılan bir komutu bozarsa kimse fark etmez.
- **Öneri:** Örnek komutları ve beklenen sonuçları içeren küçük bir standart kütüphane testi ekle.

### B4 · O1 · `pr_review.py:36` ve `SKILL.md:30`
- **Sorun:** Araç, testi atlamayı yalnız listedeki uzantılarda engelliyor; `.xcassets` içeriği ve `Package.resolved` listede yok. Talimat da yalnız araç dosyası değişen dalı (bu dal gibi) tarif etmiyor.
- **Senaryo:** Yalnız bir renk ya da ikon değişen dalda O1 ve O2'ye `N/A` yazılırsa `finish` itiraz etmez, derleme denenmemiş olur.
- **Öneri:** Listeyi tersine çevir: yalnız belge ve araç yolları muaf olsun, kalan her şey test istesin. Talimata da aynı kuralı yaz.

### B5 · O4 · `pr_review.py:140` ve `pr_review.py:582`
- **Sorun:** İki metin kontrolü gereğinden geniş.
- **Senaryo:** (1) Özet yer tutucusu raporun tamamında aranıyor; eski bir bulgu bu metni alıntılarsa `finish` hep "Özet yazılmamış" der. (2) "push yapma" ve "PR'ı açtım" cümleleri de istek sayılıp uyarı çıkarıyor.
- **Öneri:** Yer tutucuyu yalnız Özet bölümünde ara; olumsuz ve geçmiş zaman eklerini istek kalıbından çıkar.

### B6 · N14 · `docs/ROADMAP.md:3-5`
- **Sorun:** "Sıradaki iş: uygulama iskeleti" yazıyor, oysa iskelet PR #3 ile `main`'e girdi (önceden var). Bu dalın işi de yol haritasında geçmiyor.
- **Senaryo:** Yeni sohbet önce bu dosyayı okuyor; biten işi yapılacak sanır ve review kapısından haberi olmaz.
- **Öneri:** Güncel durumu Sprint 0 kapanışında güncelle, review kapısı kararını bir satırla ekle.
