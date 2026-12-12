# Belgeler, değişiklik günlükleri ve geçiş kılavuzları

Sürüm numarasını bilmek işin yarısı. Diğer yarısı API'nin o sürümde nasıl göründüğünü bilmek.

## Güven sırası

1. **Kurulu paketle gelen belgeler.** Kurulu sürümle birebir eşleşir. Örnekler: `node_modules/<paket>/README.md`, `node_modules/<paket>/docs/`, tip tanımları (`*.d.ts`), Python docstring'leri (`python -c "import paket; help(paket.fonksiyon)"`), `go doc <paket>.<Sembol>`, `cargo doc --open`, Ruby için `ri`.
2. **Resmi belge sitesi, doğru sürümde.** Sürüm seçiciyi kullan. Birçok site artık kök dizinde belgelerin düz metin haritasını içeren `llms.txt` ya da `llms-full.txt` yayımlıyor; varsa kullan.
3. **Resmi değişiklik günlüğü, sürüm notları ve geçiş kılavuzları.** Genellikle depodaki `CHANGELOG.md`, GitHub Releases ya da belgelerdeki "Upgrading" / "Migration" bölümü.
4. **Sürüm etiketindeki kaynak kod.** Belgeler yetersizse kurulu sürümün etiketindeki kodu oku.
5. **Topluluk içerikleri** (blog yazıları, soru-cevap yanıtları, eğitimler). Fikir için yararlı ama tarihine ve hedeflediği sürüme bak. Pek çok yanıt birkaç ana sürüm eskisi için yazılmıştır.

Ortamında bir belge MCP sunucusu ya da belge aracı varsa kullan; genellikle web aramasından hızlıdır. Yine de döndürdüğü belgelerin kurulu sürümle eşleştiğini kontrol et.

## Değişiklik günlüğünde ne okunmalı

Her şeyi okumana gerek yok. Şunlara bak:
- **Kırıcı değişiklikler:** kaldırılan ya da adı değişen fonksiyonlar, değişen varsayılanlar, değişen dönüş tipleri, desteği bırakılan çalışma ortamı sürümleri.
- **Kullanımdan kaldırmalar:** hâlâ çalışan ama uyarı veren şeyler ve yerlerine gelenler. Kullanımdan kalkmış API'lerle yeni kod yazma.
- **Önerilen yeni kalıplar:** yeni bir yapılandırma dosyası biçimi, yeni bir giriş noktası, yeni bir varsayılan import biçimi.
- **Güvenlik düzeltmeleri:** en az o sürümü önermek için bir sebep.

Hatırladığın sürümle güncel sürüm arasındaki her ana sürümü oku; kırıcı değişiklikler birikir.

## Belleğinin eskidiğini gösteren işaretler

- Güncel ana sürüm bildiğinden yüksek.
- Paketin adı değişmiş, yeni bir kapsama taşınmış ya da başka bir pakete katılmış.
- Belgelerdeki "Getting started" senin yazacağından farklı görünüyor: farklı kurulum komutu, farklı yapılandırma dosyası, farklı ilk kod satırları.
- README "deprecated", "archived", "maintenance mode" ya da "use X instead" diyor.
- Tip denetleyicisi ya da çalışma ortamı, bellekten yazdığın kod için bilinmeyen import, olmayan özellik ya da kullanımdan kaldırma uyarısı veriyor.

Bunlardan birini gördüğünde bellekteki sürümü yamamak yerine güncel belgelerden yeniden yaz.

## Kullanımdan kaldırma ve destek bitişi kaynakları

- npm kullanımdan kaldırılan sürümleri ve paketleri işaretler; `npm view <paket> deprecated` mesajı gösterir.
- PyPI geri çekilen sürümleri bir sebeple gösterir; birçok proje `Development Status :: 7 - Inactive` gibi sınıflandırıcılar ekler.
- GitHub arşivlenmiş depoları bir başlık şeridiyle gösterir.
- Çalışma ortamı ve framework destek bitiş tarihleri: sağlayıcının destek politikası sayfası ya da endoflife.date.

## Bulduğunu aktarmak

Baktığın bir olguya dayandığında kaynağı tek satırla belirt: "v5 geçiş kılavuzuna göre", "PyPI sayfasından, bugün kontrol edildi". Kaynağa ulaşamadıysan kodun en iyi bilgine göre yazıldığını ve düzeltme gerektirebileceğini söyle.
