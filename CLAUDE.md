# SubTrack

Türkiye odaklı abonelik ve fatura takipçisi (iOS). Dolar/euro abonelikleri TL'ye çevirir,
yenilemeden ve deneme süresi bitmeden önce hatırlatır. Hedef: App Store'da gerçek bir ürün.

## Mimari
- UIKit, MVVM-C: ViewController → ViewModel → Repository → Service / Storage.
- Ekran başka ekranı tanımaz, olayı bildirir. Geçişi Coordinator yapar.
- Bağımlılıklar protokol tipindedir ve `init` ile verilir. Singleton yok.
- Para `Decimal` ile tutulur, `Double` ile değil.
- 3. parti kütüphane eklemeden önce sor.

## Bitti tanımı
- Build ve testler geçti, ham sonuç satırı gösterildi.
- ViewModel'e eklenen her kuralın testi var.
- Review yorumları kapandı.

## Git
- `main`'e doğrudan commit yok. Her iş bir dal, her dal bir PR.
- Conventional Commits: feat / fix / test / refactor / docs / chore.
- Commit onay alınarak yapılır. Push'u ve dosya silmeyi geliştirici yapar.

## Yol haritası
- Sprintler ve güncel durum: `docs/ROADMAP.md`
