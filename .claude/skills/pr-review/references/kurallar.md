# Maddelerin açıklaması ve kaynağı

Kaynak etiketleri:
- **[Proje]** `CLAUDE.md`, `CLAUDE.local.md` ya da `docs/ROADMAP.md` içinde yazıyor.
- **[Deneyim]** Önceki iOS çalışmalarından çıkarılan kural.
- **[SkillDB]** SkillDB'nin herkese açık skill'lerinden uyarlandı. Dış kaynaktır, proje kuralı değildir.
- **[Apple]** Apple dokümanında yazıyor.
- **[Denendi]** Bu makinede Swift ile çalıştırılıp görüldü (Xcode 16.4, macOS).
- **[Öneri]** Claude'un eklemesi; projede yazılı bir dayanağı yok. İstenmezse çıkarılabilir.

## Önemli

| Madde | Neye bakılır | Kaynak |
|---|---|---|
| O1, O2 | `test` komutunun ham `** TEST SUCCEEDED **` satırı. UI testleri dahil değildir. Boş şablon testin geçmesi kanıt sayılmaz, O3'e bak. | [Proje] |
| O3 | Kuralın testi, kuralı bozunca kırılır mı? | [Proje] |
| O4 | Sıfıra düşen değer kolay unutulur. Bir işlemi iki kez yapmayı da dene. | [Deneyim] |
| O5 | Literal hassasiyet kaybedebilir: `let x: Decimal = 3.133`, `3.132999999999999488` verir. `Decimal(string:)` okuyamadığı yerde sessizce durur: `"9,99"` → `9`, `"12abc"` → `12`. `tr_TR` locale'i de yetmez: `"9.99"` → `9`, `"1.234,56"` → `1`. Metnin tamamı doğrulanmalı. | [Proje] [Denendi] |
| O6 | ViewModel `Foundation` ile yetinir. ViewController, Repository ya da Service çağırmaz. | [Proje] [Deneyim] |
| O7 | ViewController içinde `push`, `present`, başka ViewController'ın `init`'i. | [Proje] |
| O8 | `static let shared`; sınıf içinde doğrudan `URLSession.shared`, `UserDefaults.standard`. Bunlar yalnızca bağımlılıkları kuran Coordinator'da verilir. | [Proje] [Deneyim] |
| O9 | Döngü: nesne closure'ı saklar, closure nesneyi güçlü tutar. Saklanmayan closure'da (`UIView.animate`, `map`) `[weak self]` şart değildir. Tersi de hatadır: alt Coordinator'ı kimse tutmazsa hemen silinir, olaylar çalışmaz. | [Deneyim] |
| O10 | `await` sonrası arayüz güncellemesi `@MainActor` bağlamında mı? | [Deneyim] |
| O11 | Sabit ve derleme anında bilinen değerde `!` kabul edilebilir. | [Öneri] |
| O12 | 31 Ocak'a art arda iki kez bir ay eklenirse 28 Mart, ilk tarihe iki ay eklenirse 31 Mart çıkar. Silme metni gerçek aboneliğin iptal edilmediğini söylemeli. | [Proje] [Denendi] |
| O13 | `URLSession` 4xx/5xx için hata fırlatmaz. Boş `catch`, yalnız `print`, `try?` ara. İnternet yokken son kur gösterilir. | [Proje] [SkillDB: networking] |
| O14 | Token `UserDefaults`'a yazılmaz, Keychain'e yazılır. | [Apple] [SkillDB: mobile-development] |
| O15 | Yeni SPM paketi, kopyalanmış kütüphane. | [Proje] |

## Normal

| Madde | Neye bakılır | Kaynak |
|---|---|---|
| N1 | Birim testler Swift Testing ile [Deneyim]. Davranış, hata yolu, `sleep` ve ortak durum [SkillDB: testing]; o sayfa XCTest anlatır. | [Deneyim] [SkillDB: testing] |
| N2 | Tanımlanıp ekrana bağlanmayan closure'ı derleyici söylemez. | [Deneyim] |
| N3 | Birden çok yerden değişen durumda bildirim unutulur. | [Deneyim] |
| N4 | Metin ve görsel her seferinde `cellForRowAt` içinde yeniden atanır; `prepareForReuse` süren işi iptal eder ve içerik dışı durumu sıfırlar. | [Deneyim] [Apple] |
| N5 | `Task` ekran kapansa da sürer. Saklamak yetmez, `cancel()` çağrılmalı; iptal, işin içinde de denetlenir. | [Deneyim] [SkillDB: swift-concurrency] |
| N6 | İçeride çağrılan `Date()` ve `Calendar.current` testi güne ve makineye bağlar. | [Öneri] |
| N7 | `"\(tutar) TL"` yerine formatter. | [Öneri] |
| N8 | Özet'in boş hali ROADMAP'te var. | [Proje] [Deneyim] |
| N9 | Programatik görünümde `translatesAutoresizingMaskIntoConstraints = false`. | [Deneyim] |
| N10 | Erişilebilirlik kolay unutulur, ayrıca kontrol et. | [Deneyim] |
| N11 | Sprint 6'dan önce genelde N/A. "En yakın 64 bildirim tutulur" bilgisi Apple'ın yalnızca eski `UILocalNotification` dokümanında yazıyor; `UNUserNotificationCenter` için belgelenmemiş. Güvenli yol: en yakınları kendin seç, 64'ü aşma. | [Apple, eski API] [Öneri] |
| N12 | Storyboard dosyası silinip ayarı kalırsa uygulama açılışta çöker. `UserDefaults` gibi API'ler gizlilik bildiriminde neden ister. | [Deneyim] [Apple] |
| N13 | Coordinator'da kullanılmayan bağımlılık kalmasın. | [Deneyim] |
| N14 | Kapsam dışı fikir ROADMAP backlog'una yazılır. | [Proje] |
| N15 | Atıf satırı PR metninde de olmaz. | [Proje] |

## Not Important

K1, K3, K4 **[Öneri]**. K2 mevcut klasör düzeninden **[Proje]**.

## Araç kararları (hepsi [Öneri])
- Önemli'de tek açık madde onayı engeller; Normal ve Not Important engellemez.
- Claude oturumu engellenir, geliştirici yalnızca uyarılır. Claude `main`'e hiç push yapamaz **[Proje]**.
- Kapı bir hatırlatıcıdır, güvenlik duvarı değildir: GitHub sitesinden açılan PR'ı göremez.
- Test, commit'in temiz kopyasında çalışır; git'e girmeyen dosyaya (ör. `Secrets.xcconfig`) bağımlı kod orada derlenmez.
- Kod değişince rapor geçersiz olur; `review/` içindeki değişiklik bunu tetiklemez.

## Alınmayan SkillDB önerileri
- SwiftUI, Combine ve use case katmanı: proje UIKit ve MVVM-C.
- Certificate pinning: uygulamada hesap ya da gizli sunucu verisi yok.
- "Her protokole ikinci gerçek uygulama gerekir": projede bağımlılıklar kural olarak protokol tipinde.
