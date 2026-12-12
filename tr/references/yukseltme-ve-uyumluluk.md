# Yükseltme ve uyumluluk

## Uygulamada anlamsal sürümleme (semver)

- `MAJOR.MINOR.PATCH`: ana sürüm artışı seni kırabilir, ara sürüm özellik ekler, yama hata düzeltir. Söz budur; her proje bu sözü tutmaz.
- `0.y.z`: söz yok. Ara sürüm artışını ana sürüm gibi say.
- Takvim sürümleri (`2026.12.0`) uyumluluk anlamı taşımaz; değişiklik günlüğünü oku.
- Ön sürüm ekleri (`-alpha`, `-beta`, `-rc`, `.dev`, `a1`, `b2`, `rc1`, `-canary`) götürdükleri sürümden önce sıralanır.

## Ekosisteme göre aralık sözdizimi

| Ekosistem | Tipik tanım | Anlamı |
|---|---|---|
| npm | `"^1.4.2"` | `>=1.4.2 <2.0.0` (`0.x` için `^0.4.2`, `<0.5.0` demektir) |
| npm | `"~1.4.2"` | `>=1.4.2 <1.5.0` |
| Python | `"httpx>=0.28"` ya da `"django>=5.2,<6"` | kütüphaneler için alt sınır; üst sınır yalnızca bilinen bir kırılma varsa |
| Cargo | `serde = "1.0"` | varsayılan caret: `>=1.0.0 <2.0.0` |
| Go | `require example.com/mod v1.4.2` | minimum sürüm seçimi; 2 ve üstü ana sürüm farklı bir modül yoludur |
| Ruby | `gem "rails", "~> 8.0"` | `>=8.0 <9.0` |
| .NET | `Version="9.0.0"` | minimum sürüm |

Projenin zaten kullandığı geleneği izle. Uygulamalar kilit dosyasını depoya eklemeli; kütüphaneler kesin sabitleme değil aralık tanımlamalı.

## Bir sürüm önermeden önce uyumluluk kontrolleri

1. **Çalışma ortamı tabanı:** `engines.node`, `requires-python`, `rust-version`, `go` yönergesi, Java sürüm seviyesi.
2. **Eş bağımlılıklar:** eklentiler ve adaptörler ana framework'ün ana sürümüyle eşleşmeli (örneğin bir önceki ana sürüm için yazılmış bir framework eklentisi).
3. **Birlikte hareket eden kardeş paketler:** monorepo aileleri (bir framework ve CLI'ı, bir SDK ve sağlayıcı paketleri, `react` ve `react-dom`) aynı sürüm hattını paylaşmalı.
4. **Platform desteği:** bazı barındırma platformları, mobil araç zincirleri ya da sunucusuz çalışma ortamları en yeni sürümün gerisinde kalır.
5. **Geçişli çakışmalar:** varsaymak yerine kurulumu çalıştır ve çözümleyicinin uyarılarını oku.

## Adım adım güvenli yükseltme

1. Mevcut sürümleri kaydet ve başlamadan önce testlerin geçtiğinden emin ol.
2. Önemli paketlerde her seferinde bir ana sürüm yükselt; o ana sürümün geçiş kılavuzunu oku.
3. Proje resmi bir codemod sunuyorsa çalıştır, diff'ini önizle ve yalnızca gereken yollara uygula.
4. Kullanımdan kaldırma uyarılarını bir sonraki ana sürümden önce düzelt, sonra değil.
5. Her adımdan sonra tip kontrolü, testler ve derlemeyi çalıştır.
6. Kilit dosyasını güncelle ve değişiklikle birlikte commit'le.
7. Kullanıcıya özetle: hangi sürümden hangisine, kodunda ne değişti, elle neyi test etmeli.

## Ne zaman yükseltmemeli

- Kullanıcı başka bir şey istedi. Mevcut yükseltmeyi tek satırla belirt ve devam et.
- Proje bir sebeple sabitlenmiş (bir yorum, kilit dosyası notu, bilinen bir uyumsuzluk).
- Yeni sürüm bir ön sürüm.
- Yükseltme bir ana sürümü aşıyor ve kimse testleri çalıştıramıyor.

## Bilerek eski bir sürüm için yazmak

Kullanıcı eski bir sürümde kalmak zorundaysa o sürümün belgelerini oku (sürüm seçici, depodaki sürüm etiketi ya da kurulu paketle gelen belgeler), kodu ona göre yaz ve hangi yeni sürümün bulunduğunu ve yükseltmenin ne getireceğini bir kez söyle.
