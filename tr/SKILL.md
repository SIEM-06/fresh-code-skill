---
name: fresh-code
description: Kodu eğitim belleğindeki eski bilgiyle değil, kütüphanelerin, framework'lerin, çalışma ortamlarının ve araçların güncel sürümleriyle yaz. Bir bağımlılık eklemek ya da sabitlemek, yeni proje iskeleti kurmak, kurulum komutu yazmak, üçüncü taraf bir kütüphane veya SDK'nın API'sini çağırmak, sürüm etiketli Dockerfile veya CI yapılandırması yazmak, projeyi yükseltmek ya da taşımak, veya sürüm uyumsuzluğundan kaynaklanabilecek bir hatayı (bilinmeyen import, olmayan metot, kullanımdan kalkmış seçenek) ayıklamak üzereyken bu skill'i kullan. Kullanıcı kodda bir şeyin "en güncel", "modern", "en yeni" ya da "en doğru" yolunu sorduğunda da kullan; sürümden hiç bahsetmese bile.
---
# Fresh Code

Yazılım ekosistemi hakkındaki bilgin bir anlık görüntü. O görüntü alındığından beri paketler yeni ana sürümler çıkardı, API'ler yeniden adlandırıldı ya da kaldırıldı, varsayılanlar değişti, bazı kütüphaneler yerini başkalarına bıraktı. Yalnızca bellekten yazılan kod çoğu zaman eski bir sürüm kurar, artık var olmayan bir metodu çağırır ya da bakımcıların artık önermediği bir kalıbı kullanır.

Bu skill yazmadan önce kontrol etmeni sağlar: güncel kararlı sürümü bul, nelerin değiştiğini oku, güncel belgeleri izle ve neyi doğruladığını söyle. Amaç bugünün araçlarıyla bugün çalışan kod ve doğrulayamadığın her şey hakkında dürüst bir not.

## Temel ilkeler

1. **Sürümler olgudur ve olguların son kullanma tarihi vardır.** Bakabiliyorsan üçüncü taraf bir paketin sürüm numarasını, varsayılanını ya da API imzasını asla bellekten söyleme. Bakamıyorsan değerin bellekten geldiğini ve eskimiş olabileceğini belirt.
2. **Önündeki proje "en yeni"nin önüne geçer.** Var olan bir projede, hangi API'ye göre yazacağını manifest ve kilit dosyasındaki sürümler belirler. Kurulu olanla çalışan kod yaz. Yükseltmeyi ayrıca öner; başka bir işin yan etkisi olarak ana sürümü asla sessizce yükseltme.
3. **En yeni herhangi bir şey değil, en yeni kararlı sürüm.** Varsayılan olarak en yeni kararlı sürümü kullan. Ön sürümleri (alpha, beta, rc, canary, nightly) yalnızca kullanıcı isterse ya da gereken özellik başka hiçbir yerde yoksa kullan ve bunu söyle.
4. **Uyumlu olan en yeniden iyidir.** Bir sürüm ancak yığının geri kalanıyla çalışıyorsa doğrudur: dil çalışma ortamı, eş bağımlılıklar (peer dependencies), framework, platform. Bir sürüm önermeden önce bu kısıtları kontrol et.
5. **Paketin gerçekten var olduğunu doğrula.** Modeller bazen akla yatkın paket adları uydurur ve saldırganlar bu adları kaydeder ("slopsquatting"). Her yeni bağımlılığı resmi kayıt deposunda doğrula: doğru ad, gerçek bakımcı, gerçek indirme sayısı, yakın tarihli sürümler.
6. **Kaynağını göster.** Kullanıcıya hangi sürümleri kullandığını, nerede ve hangi tarihte kontrol ettiğini söyle. Doğruladığınla varsaydığını ayır.

## Ne zaman ve ne kadar kontrol etmeli

Çabayı riske göre ayarla. Kontrol birkaç saniye sürer; yanlış bir sürüm kullanıcıya bir öğleden sonraya mal olabilir.

| Durum | Ne yapmalı |
|---|---|
| Yeni bağımlılık eklemek, kurulum komutu yazmak, proje iskeleti kurmak | Her paketin en yeni kararlı sürümüne ve çalışma ortamı gereksinimlerine bak. |
| Hızlı değişen bir kütüphanenin API'sini kullanmak (yapay zeka SDK'ları, web framework'leri, ORM'ler, bulut SDK'ları, derleme araçları, son bir iki yılda ana sürüm çıkaran her şey) | Sürüme bak, sonra çağıracağın API'ler için güncel belgeleri ya da geçiş kılavuzunu oku. |
| Dockerfile, CI iş akışı veya çalışma ortamı yapılandırması yazmak (`node:`, `python:`, `actions/checkout@`, `engines`, `python_requires`) | Çalışma ortamının güncel desteklenen ya da LTS hattını ve her action veya temel imajın güncel ana sürümünü kontrol et. |
| Yükseltme veya taşıma | Geçtiğin her ana sürümün değişiklik günlüğünü ve resmi geçiş kılavuzunu oku. Bkz. `references/yukseltme-ve-uyumluluk.md`. |
| Sürüm sorunu kokan bir hata (`ImportError`, `has no attribute`, `is not a function`, "deprecated", kurulumdan sonra tip hataları) | Önce kurulu sürüme, sonra tam o sürümün belgelerine bak. |
| Standart kütüphane, dil sözdizimi, kararlı algoritmalar, değiştirmediğin sabitlenmiş sürümlü bir proje | Sorgu gerekmez. Projenin zaten kullandığını kullan. |

## İş akışı

### 1. İnternetten önce projeyi oku
Bir proje varsa önce zaten neyi kullandığını öğren:
- **Manifest ve kilit dosyaları:** `package.json` + `package-lock.json`/`pnpm-lock.yaml`/`yarn.lock`/`bun.lock`, `pyproject.toml` + `uv.lock`/`poetry.lock`/`requirements*.txt`, `Cargo.toml` + `Cargo.lock`, `go.mod`, `Gemfile.lock`, `*.csproj`, `composer.lock`, `pubspec.lock`, `mix.lock`, `pom.xml`/`build.gradle*`.
- **Kurulu sürümler:** `npm ls <paket>`, `pip show <paket>`, `uv pip show <paket>`, `cargo tree -i <paket>`, `go list -m <modül>`, `bundle info <gem>`.
- **Çalışma ortamı:** `.nvmrc`, `.node-version`, `.python-version`, `engines`, `requires-python`, `rust-toolchain.toml`, `go.mod` içindeki `go` satırı, Dockerfile temel imajı.

Hangi belgeleri okuyacağını bu sayılar belirler. Kullanıcı üstüne yeni bir şey isterse onlarla uyumlu tut.

### 2. Güncel kararlı sürümü bul
Blog yazısına değil, resmi kaynağa sor:
- Kod çalıştırabiliyorsan paketteki betiği kullan:
  `python scripts/latest.py npm:next pypi:fastapi crates:tokio go:github.com/gin-gonic/gin`
  Yalnızca Python standart kütüphanesiyle npm, PyPI, crates.io, Go modül proxy'si, RubyGems, NuGet, Packagist, pub.dev, Hex, Maven Central ve GitHub sürümlerini sorgular.
- Ya da ekosistemin kendi CLI'ını (`npm view <paket> version`, `pip index versions <paket>`, `cargo search <crate>`, `go list -m -versions <modül>`) veya kayıt deposu API'sini kullan. Tüm uç noktalar `references/kayit-depolari.md` içinde.
- Kod çalıştıramıyorsan web araması yap ve kayıt deposu sayfasını ya da projenin sürümler sayfasını aç. Çoğu zaman eskimiş olan arama özetleri yerine kayıt deposunu tercih et.

Son sürümün ne zaman yayımlandığına da bak. Yıllardır sürüm çıkmamış bir paket terk edilmiş olabilir; bakımcıların bir halef gösterip göstermediğini kontrol et.

### 3. Farkı ölç ve neyin değiştiğini oku
Güncel sürümü hatırladığınla karşılaştır. O zamandan beri bir ana sürüm (0.x paketlerde bir ara sürüm) çıktıysa hatırladığın API'nin yanlış olabileceğini varsay:
- Aradaki sürümlerin sürüm notlarını ya da `CHANGELOG` dosyasını oku; kırıcı değişikliklere ve kullanımdan kaldırmalara odaklan.
- Varsa resmi geçiş kılavuzunu oku.
- Kurulu sürümle eşleşen belgeleri tercih et. Birçok paket belgelerini paketin içinde taşır (örneğin `node_modules/<paket>/docs/` altında), birçok belge sitesinde sürüm seçici ya da `llms.txt` vardır. Bkz. `references/belgeler-ve-degisiklik-gunlukleri.md`.

### 4. Kodu güncel yoldan yaz
- Hatırladığın değil, güncel belgelerin gösterdiği API'leri ve kalıpları kullan. Belgeler yeni önerilen bir yaklaşım gösteriyorsa (yeni yapılandırma biçimi, yeni giriş noktası, yeniden adlandırılmış import) onu kullan ve değişikliği tek satırla belirt.
- Sürümleri ekosistemin beklediği şekilde sabitle ya da sınırla: `package.json` içinde caret aralığı, `pyproject.toml` içinde alt sınır, tekrarlanabilirlik önemliyse Dockerfile temel imaj etiketinde kesin sürüm. Kendi şemanı uydurma.
- Kurulum komutlarını projenin kullandığı araçla yaz (npm mi pnpm mi bun mı, pip mi uv mi poetry mi).
- Kullanıcının çalışma ortamını aklında tut: onun desteklediğinden yeni sözdizimi ya da standart kütüphane özelliği kullanma.

### 5. Doğrula
Kod çalıştırabiliyorsan kur ve çalıştır: tip kontrolü, test paketi, derleme ya da paketi içe aktarıp API'yi çağıran iki satırlık bir duman testi. Baktığın ama hiç kurmadığın bir sürüm, API hakkında hâlâ bir tahmindir.

Kod çalıştıramıyorsan hangi kısımların güncel belgelere göre kontrol edildiğini, hangilerinin edilmediğini söyle.

### 6. Raporla
Bağımlılık ekleyen ya da değiştiren kodun sonuna kısa bir sürüm notu koy:

```
Sürümler (2026-12-12'de npm ve PyPI üzerinde kontrol edildi):
- next 16.x (en yeni kararlı), react 19.x
- fastapi 0.1xx, Python >= 3.9 gerektirir
Doğrulanmadı: X için seçeneğin tam adı; çalışmazsa belgelerden teyit edin.
```

Kısa tut. Paket başına bir satır yeter; yeni bağımlılık içermeyen tek satırlık bir cevapta not gerekmez.

## Dikkat edilecekler

- **`latest` etiketi her zaman en büyük numara değildir.** npm'in `latest` dist-tag'i bakımcıların önerdiği sürümdür; `next` ya da `canary` altında daha yüksek bir sürüm olabilir. Kararlı sürüm için etikete güven.
- **Arama sonuçları geriden gelir.** Arama özetleri ve soru-cevap yanıtları çoğu zaman eski sürümü gösterir. Kayıt deposunu ya da resmi belgeleri aç.
- **Adı değişen ve taşınan paketler.** Bazı paketler bir ana sürümde yeni bir ada ya da kapsama (scope) taşınır; eski ad çalışmaya devam eder ama güncelleme almaz. Uzun süredir sürüm çıkmamış bir pakette README'de ya da depoda "taşındı" veya "kullanımdan kaldırıldı" notu ara.
- **Eş bağımlılıklar ve çalışma ortamı tabanları.** Bir kütüphanenin yeni ana sürümü çoğu zaman daha yeni bir çalışma ortamı (Node, Python, Java) ya da daha yeni bir framework ister. Önermeden önce `engines`, `requires-python`, `peerDependencies`, `rust-version` alanlarına bak.
- **0.x paketler ara sürümde kırılır.** Semver'de `0.y.z` hiçbir kararlılık sözü vermez; ara sürüm artışını kırıcı say.
- **Geri çekilmiş ve kullanımdan kaldırılmış sürümler.** PyPI sürümleri geri çekebilir (yank), npm kullanımdan kaldırabilir, crates.io geri çekebilir. Bunlara sabitleme yapma.
- **Docker etiketleri yer değiştirir.** `latest`, `lts` ve yalnızca ana sürümlü etiketler altından kayar. Hareketli etiketle sabitlenmiş etiket arasındaki ödünleşimi belirt ve tekrarlanabilirlik önemliyse sabitle.
- **GitHub Actions da değişir.** `actions/checkout@v3` birkaç ana sürüm geride olabilir. Action'ın sürümler sayfasına bak.
- **Aşırı düzeltme yapma.** Kullanıcı açıkça eski bir sürüm istiyorsa (eski sistem, kurumsal kısıtlar) o sürüm için yaz ve yenisinden yalnızca bir kez bahset.
- **Tarih konusunda yanılmak.** Güncel tarihi de bellekten varsayma; "kontrol edildi" yazarken bağlamdaki ya da ortamdaki tarihi kullan.

## Başvuru dosyaları

| İhtiyaç | Dosya |
|---|---|
| Her ekosistem için kayıt deposu uç noktaları ve CLI komutları, çalışma ortamı sürüm hatları | `references/kayit-depolari.md` |
| Güncel belgeleri, değişiklik günlüklerini, geçiş kılavuzlarını ve kullanımdan kaldırmaları bulmak | `references/belgeler-ve-degisiklik-gunlukleri.md` |
| Semver, aralıklar, kilit dosyaları, eş bağımlılıklar, güvenli yükseltme adımları | `references/yukseltme-ve-uyumluluk.md` |
| Resmi kayıt depolarından en yeni sürümleri sorgulayan betik | `scripts/latest.py` |

Bir başvuru dosyasını yalnızca iş gerektirdiğinde oku.
