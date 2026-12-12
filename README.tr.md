# Fresh Code (Claude Skill)

**Geçen yılın kütüphanelerine göre yazılmış kodu bırakın.** Fresh Code, Claude'un kullandığı her kütüphanenin, framework'ün, çalışma ortamının ve aracın güncel sürümünü kontrol etmesini, nelerin değiştiğini okumasını ve kodu eğitim anındaki bilgiye değil güncel belgelere göre yazmasını sağlayan bir Claude skill'idir.

[English README](README.md)

## Sorun

Bir dil modeli yazılım ekosistemini bir kez öğrenir, ekosistem ise hareket etmeye devam eder. Yeni ana sürümler çıkar, fonksiyonların adı değişir, varsayılanlar değişir, paketler kullanımdan kalkar. Bu yüzden bellekten yazılan kod çoğu zaman:

- eski bir ana sürümü ya da çalışma ortamınızı artık desteklemeyen bir sürümü kurar,
- adı değişmiş ya da kaldırılmış bir API'yi çağırır,
- bakımcıların yerine yenisini koyduğu bir yapılandırma biçimini ya da kalıbı kullanır,
- en kötü durumda hiç var olmamış (ve birinin bilerek kaydetmiş olabileceği) bir paket adını kurar.

Fresh Code "bellekten yaz" alışkanlığını kısa ve disiplinli bir rutine dönüştürür.

## Ne yapar

- **Önce projenizi okur.** Hangi sürüme göre yazılacağını manifest, kilit ve çalışma ortamı dosyaları belirler. Sabitlediğiniz sürümler "en yeni"nin önüne geçer; yükseltmeler ayrıca önerilir, araya sıkıştırılmaz.
- **Güncel kararlı sürümü** resmi kayıt deposundan bulur (npm, PyPI, crates.io, Go proxy, RubyGems, NuGet, Packagist, pub.dev, Hex, Maven Central, GitHub sürümleri); siz istemedikçe alpha, beta ve canary sürümleri atlar.
- **Farkı ölçer.** Claude'un eğitiminden sonra bir ana sürüm çıktıysa kod yazmadan önce değişiklik günlüğünü ve geçiş kılavuzunu okur.
- **Kodu güncel yoldan yazar**, kurulum komutlarını gerçekten kullandığınız paket yöneticisiyle verir.
- **Uyumluluğu kontrol eder:** çalışma ortamı tabanları, eş bağımlılıklar, birlikte hareket etmesi gereken paketler.
- **Uydurma paketlere karşı korur:** her yeni bağımlılığın kayıt deposunda gerçekten var olduğunu doğrular.
- **Doğrular ve raporlar.** Mümkünse kodu çalıştırır ve kısa bir notla bitirir: hangi sürümler, nerede, hangi tarihte kontrol edildi, neler teyit edilemedi.

Çabayı riske göre ayarlar: yeni bir bağımlılık ya da hızlı değişen bir SDK için sorgu yapar, standart kütüphane kodu için yapmaz.

## Yardımcı betik

`scripts/latest.py`, resmi kayıt depolarından en yeni kararlı sürümü sorgular. Yalnızca standart kütüphane, Python 3.8+.

```bash
$ python scripts/latest.py npm:react pypi:fastapi crates:serde go:github.com/gin-gonic/gin maven:com.google.guava:guava
```

Seçenekler: makine tarafından okunabilir çıktı için `--json`, ön sürümleri dahil etmek için `--pre`. Var olmayan bir paket açık bir "not found" hatası ve sıfırdan farklı çıkış kodu döndürür.

## İçerik

| Alan | Dosya |
|---|---|
| İlkeler, ne zaman kontrol edilmeli, altı adımlı iş akışı, dikkat edilecekler | `tr/SKILL.md` |
| Ekosistem başına kayıt deposu uç noktaları ve CLI komutları, çalışma ortamı sürüm hatları, paket varlık kontrolü | `tr/references/kayit-depolari.md` |
| Sürümle eşleşen belgeler, değişiklik günlükleri, geçiş kılavuzları, kullanımdan kaldırmalar | `tr/references/belgeler-ve-degisiklik-gunlukleri.md` |
| Semver ve aralık sözdizimi, uyumluluk kontrolleri, güvenli yükseltme adımları | `tr/references/yukseltme-ve-uyumluluk.md` |
| Sürüm sorgulama betiği | `scripts/latest.py` (Türkçe sürümde `tr/scripts/latest.py`) |
| Elle test senaryoları ve betik için birim testleri | `tests/` |

## Kurulum

**Claude Code eklentisi (tek komut)**

```text
/plugin install fresh-code --marketplace SIEM-06/fresh-code-skill
```

Ya da marketplace'i bir kez ekleyip oradan kurun: `/plugin marketplace add SIEM-06/fresh-code-skill`, ardından `/plugin install fresh-code@fresh-code-skill`. Tüm skill'lerim tek bir marketplace'te de var: `/plugin marketplace add SIEM-06/claude-profession-skills`.

**Claude Code (elle kopyalama)**

```bash
git clone https://github.com/SIEM-06/fresh-code-skill.git
cp -r fresh-code-skill/tr ~/.claude/skills/fresh-code
```

(İngilizce sürüm için depo klasörünün kendisini kopyalayın.)

**Claude uygulaması (claude.ai / masaüstü)**

1. `tr/` klasörünü zip'leyin (`SKILL.md`, `references/` ve `scripts/` içermeli).
2. Zip'i Ayarlar'daki Skills bölümüne yükleyin.

Skill en iyi, Claude web'de arama yapabildiğinde ya da kod çalıştırabildiğinde çalışır. İkisi de yoksa hangi sürümlerin bellekten geldiğini ve bunları nasıl kendiniz kontrol edebileceğinizi yine söyler.

## Kullanım

Claude dış paketlere bağlı kod yazdığında kendiliğinden devreye girer. Örnek istekler:

- "Veritabanı ve testlerle yeni bir FastAPI projesi kur."
- "Bu Next.js uygulamasına kimlik doğrulama ekle."
- "Bu servis için bir Dockerfile ve CI iş akışı yaz."
- "Bu projeyi framework'ün en yeni sürümüne yükselt."
- "Bir paketi güncelledikten sonra `has no attribute` hatası alıyorum. Neden?"

## Testleri çalıştırma

```bash
python -m pytest tests      # ya da: python tests/test_latest.py
```

## Sınırlar

Skill Claude'a bakmayı öğretir; bir kayıt deposunu ya da belge sitesini olduğundan daha doğru yapamaz. Sorgular ağ erişimi gerektirir. Bu depodaki örneklerde geçen sürüm numaraları açıklama amaçlıdır ve eskiyecektir; skill'in kendisi hiçbir sürümü sabit kodlamaz.

## Lisans

[MIT](LICENSE)
