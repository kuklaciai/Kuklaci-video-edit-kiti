# Kuklaci Video Edit Kiti

![Kuklacı Video Edit Kiti](gorseller/kapak.png)

Yapay zeka ajanıyla video yapmak için sıra, araç listesi, kontrol listesi ve yerel altyazı aracı.

**[Başla](#başlamak-için)** · [Brif şablonu](BRIF-SABLONU.md) · [Stil şablonu](STIL-SABLONU.md) · [Kontrol listesi](KONTROL-LISTESI.md) · [YouTube](https://www.youtube.com/@kuklaciai)

Windows &nbsp;|&nbsp; FFmpeg ve uv &nbsp;|&nbsp; [MIT lisansı](LICENSE)

Başkalarının araçları burada kopyalanmaz, kendi sayfalarına link verilir.

## Başlamak için

FFmpeg ve [uv](https://docs.astral.sh/uv/) gerekir.

```powershell
winget install Gyan.FFmpeg
winget install astral-sh.uv
uv run --with faster-whisper dokum.py video.mp4
```

İlk çalıştırmada konuşma modeli iner. Sonuç, videonun yanındaki `edit` klasörüne yazılır: kelime zamanlı JSON ve SRT altyazı.

## Üretim sırası

1. **Brif:** Kime, ne anlatıyorsun, kaç dakika? [BRIF-SABLONU.md](BRIF-SABLONU.md)
2. **Metin:** İlk 15 saniyede vaat, sonra tek tek bölümler.
3. **Stil:** Renk, yazı tipi, hareket kuralı. [STIL-SABLONU.md](STIL-SABLONU.md)
4. **Ses:** Görüntüden önce. Görüntü sese oturur, ses görüntüye değil.
5. **Döküm:** `dokum.py` ile kelime zamanlarını çıkar.
6. **Sahne listesi:** Hangi kelimede ekranda ne değişecek?
7. **Örnek kareler:** Bütün videoyu üretmeden önce birkaç kareyi onayla.
8. **Render:** Sahne sahne. Hata çıkarsa yalnız o sahneyi yeniden üret.
9. **Ses karışımı:** Müzik konuşmanın altında kalsın.
10. **Kontrol:** [KONTROL-LISTESI.md](KONTROL-LISTESI.md)

## Hangi iş için hangi araç?

| İhtiyaç | Araç |
|---|---|
| Kesme, birleştirme, dönüştürme | [FFmpeg](https://ffmpeg.org/) |
| Kodla hareketli grafik | [HyperFrames](https://github.com/heygen-com/hyperframes), [Remotion](https://github.com/remotion-dev/remotion), [Motion Canvas](https://github.com/motion-canvas/motion-canvas) |
| Konuşma kaydını kurgulama | [Auto-Editor](https://github.com/WyattBlue/auto-editor), [Herk Edit Kit](https://github.com/nateherkai/herk-edit-kit) |
| Hazır film stilleri | [Lemo-Opuscar](https://github.com/lemomo-ai/lemo-opuscar) |
| Tarayıcıda 3D | [three.js](https://github.com/mrdoob/three.js) |
| Tam 3D sahne | [Blender](https://www.blender.org/) ve [MCP for Blender](https://github.com/ahujasid/mcp-for-blender) |
| Piksel efekt | [PixelFx](https://github.com/patch-gg/pixelfx) |
| Nesneyi arka plandan ayırma | [SAM 2](https://github.com/facebookresearch/sam2) |
| Fotoğrafa derinlik verme | [Depth Anything V2](https://github.com/DepthAnything/Depth-Anything-V2) |
| Videodan karaktere hareket | [RGBMocap](https://github.com/zwukong/RGBMocap), [vid2anim](https://github.com/mehulcode12/vid2anim) |
| Örnek videoyu inceleme | [Rea Video](https://github.com/JuneYaooo/rea-video), [claude-video](https://github.com/bradautomates/claude-video) |
| Premiere ve Resolve'a aktarma | [OpenTimelineIO](https://github.com/AcademySoftwareFoundation/OpenTimelineIO) |
| Bilgisayarda seslendirme | [Piper](https://github.com/OHF-Voice/piper1-gpl), [VoxCPM](https://github.com/OpenBMB/VoxCPM), [Chatterbox](https://github.com/resemble-ai/chatterbox) |

Hepsini kurma. Bir ihtiyaç çıkınca tek araç kur, çalışınca sonrakine geç.

## Ses ve görsel bulma

| Kaynak | Ne var | Dikkat |
|---|---|---|
| [YouTube Ses Kitaplığı](https://studio.youtube.com/) | Müzik ve efekt | Atıf isteyen parçaları ayır |
| [Freesound](https://freesound.org/) | Ses efekti | Lisans filtresinde CC0 seç |
| [Poly Haven](https://polyhaven.com/) | 3D model, doku, ışık | CC0 |
| [Google Fonts](https://fonts.google.com/) | Yazı tipi | Türkçe harfleri dene |
| [Pixabay](https://pixabay.com/), [Unsplash](https://unsplash.com/) | Fotoğraf ve video | Güncel lisans sayfasını oku |
| Pinterest, Dribbble | İlham | Görseli videona koyma, yalnız tarzını incele |

Kullandığın her dosyanın linkini ve lisansını bir listeye yaz. Başkasının sesini izni olmadan klonlama.

Lisans: MIT
