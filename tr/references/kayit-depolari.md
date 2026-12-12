# Kayıt depoları: güncel sürüm nerede

Arama sonuçları yerine her zaman resmi kayıt deposunu tercih et. `scripts/latest.py` aşağıdaki uç noktaları kullanır.

## Paket kayıt depoları

| Ekosistem | CLI (proje içinde) | Açık API (en yeni kararlı) | Notlar |
|---|---|---|---|
| JavaScript / TypeScript (npm) | `npm view <paket> version`, `npm view <paket> dist-tags`, `npm outdated` | `https://registry.npmjs.org/<paket>/latest` | `dist-tags.latest` önerilen kararlı sürümdür. Kapsamlı adlar `@` işaretini korur: `@kapsam%2Fad` ya da `@kapsam/ad`. Aynı belgede `engines` ve `peerDependencies` alanlarına bak. |
| Python (PyPI) | `pip index versions <paket>`, `uv pip list --outdated`, `pip list --outdated` | `https://pypi.org/pypi/<paket>/json` -> `info.version` | `info.requires_python` çalışma ortamı tabanını verir. `releases` tüm sürümleri listeler; dosyalar `yanked` olabilir. |
| Rust (crates.io) | `cargo search <crate> --limit 1`, `cargo update --dry-run` | `https://crates.io/api/v1/crates/<crate>` -> `crate.max_stable_version` | Açıklayıcı bir `User-Agent` ister. Bir sürümdeki `rust_version` MSRV'yi verir. |
| Go (modül proxy) | `go list -m -versions <modül>`, `go list -m -u all` | `https://proxy.golang.org/<modül>/@latest` | Modül yolundaki büyük harfler `!` + küçük harf olarak kaçışlanır. 2 ve üstü ana sürümler farklı bir yoldadır (`/v2`). |
| Ruby (RubyGems) | `gem list <gem> --remote`, `bundle outdated` | `https://rubygems.org/api/v1/versions/<gem>/latest.json` | |
| .NET (NuGet) | `dotnet list package --outdated` | `https://api.nuget.org/v3-flatcontainer/<id-küçük-harf>/index.json` | Liste ön sürümleri de içerir (`-` içerirler). |
| PHP (Packagist) | `composer outdated`, `composer show -l <paket>` | `https://repo.packagist.org/p2/<vendor>/<paket>.json` | `~dev` varyantlarını yalnızca istenirse kullan. |
| Dart / Flutter (pub.dev) | `dart pub outdated`, `flutter pub outdated` | `https://pub.dev/api/packages/<paket>` -> `latest.version` | `pubspec.yaml` içindeki SDK kısıtına bak. |
| Elixir (Hex) | `mix hex.outdated` | `https://hex.pm/api/packages/<paket>` -> `latest_stable_version` | |
| Java / Kotlin (Maven Central) | `mvn versions:display-dependency-updates`, Gradle `dependencyUpdates` eklentisi | `https://repo1.maven.org/maven2/<grup/yol/olarak>/<artifact>/maven-metadata.xml` | `-jre`, `.Final`, `.RELEASE` gibi niteleyiciler normal sürümdür; `-M1`, `-RC1`, `-SNAPSHOT` değildir. |
| Swift (SwiftPM) | `swift package show-dependencies` | paketin GitHub sürümleri ya da etiketleri | Çoğu paket merkezi bir kayıt deposu kullanmaz. |
| C / C++ | vcpkg, Conan | projenin sürümler sayfası | Paket yöneticisinin port sürümüne de bak; asıl projenin gerisinde kalabilir. |

## GitHub'daki sürümler

- En yeni sürüm: `https://api.github.com/repos/<sahip>/<depo>/releases/latest` (`tag_name`).
- `gh` ile: `gh api repos/<sahip>/<depo>/releases/latest --jq .tag_name`.
- Anonim istekler hız sınırına takılır; betik yazarken `GITHUB_TOKEN` ayarla.
- Bazı projeler sürüm değil yalnızca etiket yayımlar: `https://api.github.com/repos/<sahip>/<depo>/tags`.

Bunu CLI'lar, GitHub Actions (`actions/checkout`, `actions/setup-node`, ...) ve kayıt deposunda yayımlanmayan her şey için kullan.

## Çalışma ortamları ve sürüm hatları

Çalışma ortamlarında üretim için doğru cevap nadiren "en yeni"dir. Güncel LTS'yi ya da kullanıcının platformunun desteklediği en yeni sürümü tercih et ve destek bitiş tarihlerine bak.

| Çalışma ortamı | Nereye bakılır |
|---|---|
| Node.js | `https://nodejs.org/dist/index.json` (`lts` alanı LTS hattını adlandırır); nodejs.org'daki sürüm takvimi |
| Python | python.org indirme sayfası ve devguide'daki Python sürümlerinin durumu sayfası |
| Java | JDK sağlayıcısının sayfası (Adoptium, Oracle, Amazon Corretto); üretimde genelde LTS hatları seçilir |
| Go | `https://go.dev/dl/?mode=json` |
| Rust | `https://static.rust-lang.org/dist/channel-rust-stable.toml` ya da Rust blogu |
| .NET | .NET destek politikası sayfası (LTS ve STS) |
| Hepsi | endoflife.date, yüzlerce ürün için sürüm hatlarını ve destek bitiş tarihlerini listeler |

## Konteyner imajları

- Docker Hub etiketleri: `https://hub.docker.com/v2/repositories/library/<imaj>/tags?page_size=50` (resmi imajlar) ya da imajın sayfası.
- `latest` yerine belirli bir ana ya da ara sürüm etiketi ile dağıtım varyantını tercih et (`python:3.x-slim`, `node:<lts>-alpine`).
- Tekrarlanabilir derlemeler için digest ile sabitle ve bunu belirt.

## Paket varlık kontrolü (yeni bir şey eklemeden önce)

1. Tam ad resmi kayıt deposunda bulunuyor (404 var olmadığı anlamına gelir; yakın bir ad tahmin etme).
2. Kayıt deposundaki depo bağlantısı beklediğin projeye gidiyor.
3. Gerçek kullanımı var (indirmeler, bağımlı paketler) ve yakın tarihli bir sürümü var.
4. Ad popüler bir paketin yakın bir yazım hatası değil (`reqeusts`, `python-dateutils`).

Bunlardan biri başarısız olursa kurma; dur ve kullanıcıya söyle.
