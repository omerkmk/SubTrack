---
name: pr-review
description: SubTrack'te bir dalı PR'dan önce checklist ile denetler ve review/<ozet>-pr-review.md raporunu yazar. Kullanıcı "PR review yap", "değişiklikleri denetle", "PR açmaya hazır mı" dediğinde ve push ya da PR'dan önce kullan; "Review yapılmadı" uyarısı gelince de bunu çalıştır. Uygulama kodunu değiştirmez.
---

# PR review

Dalın commit'lenmiş değişikliklerini denetle, sonucu `review/` altına yaz. Push kapısı bu rapora
bakar: raporsuz ya da onaysız dalda Claude oturumu push yapamaz, geliştirici uyarı görür.

Kodu Ömer yazar, sen denetlersin. Uygulama kodunu düzeltme; sorunu ve çözüm yönünü anlat.

## Kim denetler?
Kodu bu oturum yazdıysa ya da yazılırken yönlendirdiyse 1-5. adımları temiz bağlamlı bir alt ajana
yaptır (Agent, `general-purpose`): bu dosyanın yolunu ver, kendi görüşünü ekleme; 6. adımı sen yap.
Yazan göz kendi hatasını kaçırır. O alt ajan sensen adımları kendin yürüt.

## Adımlar
Komutları repo kökünden çalıştır: `python3 .claude/skills/pr-review/scripts/pr_review.py <komut>`

1. **Aç:** `start <ozet>`. Özet, geliştirmenin kısa adıdır (`start abonelik-listesi`). Boş bırakılırsa
   dal adından gelir. Aynı dalın sonraki turlarında özet verme; checklist sıfırlanır, eski bulgular
   raporun sonuna taşınır. Commit'lenmemiş dosya uyarısı gelirse Ömer'e söyle, onlar kapsam dışıdır.
2. **Oku:** `CLAUDE.md`, varsa `CLAUDE.local.md`, `docs/ROADMAP.md` ve
   [references/kurallar.md](references/kurallar.md). Sonra raporun başındaki `base` ile
   `git diff <base>...HEAD`; değişen her Swift dosyasını baştan sona, gerekiyorsa çağıranlarıyla.
   Diff tek başına bağlamı göstermez.
3. **Test et:** `test` (Bash `timeout: 600000`). HEAD'in temiz kopyasını test eder, ham sonucu O1 ve
   O2'ye kendisi yazar. Bu commit için zaten yazılmışsa tekrarlama. Geçen test yalnız boş Xcode
   şablonuysa bunu raporda söyle. Yalnız belge değiştiyse çalıştırma, O1 ve O2'ye
   `N/A: yalnız belge değişti` yaz.
4. **Doldur:** Her maddede `KANIT YAZ` yerine baktığın yeri yaz.
   - Geçti: `[x]` ve `SummaryCoordinator.swift:19` gibi somut kanıt.
   - Konusu yok: `[x]` ve `N/A: neden`.
   - Kaldı: `[ ]`, kısa neden ve Bulgular'da madde.
   - Denenmedi (VoiceOver, kısıt çakışması gibi çalıştırmadan bilinemeyen şey): `[ ]`, `denenmedi` ve
     Bulgular'da tek satır: `Denenmedi: N9, N10`. Geçmiş gibi işaretleme.
   - Maddenin yalnız bir kısmı ilgiliyse o kısmı denetle, kanıta hangisi olduğunu yaz.
5. **Bitir:** `finish`. Eksik varsa listeler; tamamsa kararı yazar. Kararı elle yazma.
6. **Bildir:** Kararı, ham test satırını, önce Önemli bulguları ve denenmeyenleri söyle. Raporun dala
   commit'lenmesini öner (`docs: ... review raporunu ekle`); commit Ömer'in onayıyla yapılır.

## Bulgu biçimi

```markdown
### B1 · O9 · `SummaryViewModel.swift:42`
- **Sorun:** tek cümle.
- **Senaryo:** hangi durumda ne olur?
- **Öneri:** ne değişmeli? (kodu yazma, tarif et)
```

Geçen bir maddeye de bulgu yazılabilir (bugün sorun değil ama ileride olur gibi). Bulgu yoksa
`Bulgu yok` yaz. Somut senaryosu olmayan şeyi bulgu yapma; emin değilsen başına
"Emin değilim" yaz. Zevk farkını yalnızca Not Important'a koy. Değişiklikten önce de var olan sorunu
"önceden var" diye belirt ve maddeyi onun yüzünden düşürme.

## Karar
- Önemli'de `[ ]` varsa `changes-requested`. Yoksa `approved`; Normal ve Not Important engellemez.
- Rapor, denetlenen koda bağlıdır. `review/` dışında bir şey değişirse yeni tur gerekir.
- Push ya da PR'ı `commit`/`checkout` ile aynı komuta zincirleme; kapı neyin gideceğini göremez.
- Kapıyı aşmak için raporu gevşetme, `--no-verify` kullanma. Kural yanlışsa Ömer'e söyle.

## Kurulum (her klonda bir kez)
`install` komutu `.git/hooks/pre-push` dosyasını kurar; git bu dosyayı depoyla taşımaz.
Claude hook'ları `.claude/settings.json` içindedir.
