# Sığınak: internetsiz hayatta kalma platformu

Küresel internet/elektrik kesintisinde çalışacak şekilde tasarlandı. İçerik tek bir kaynaktan üretilir (`scripts/make_content.py` → `content/guides.json`) ve üç biçimde sunulur:

| Biçim | Yer | Not |
|---|---|---|
| **Tek dosya** | `standalone/index.html` | Çift tıkla aç. Ağ, kütüphane, yazı tipi gerektirmez. Telefona, USB belleğe, e-postaya kopyalanabilir. En dayanıklı seçenek. |
| **Masaüstü uygulaması** | `src-tauri/` (Rust + Tauri 2) + `src/` (Next.js) | macOS, Linux, Windows. USB GNSS (NMEA) okuma ve çevrimdışı vektör harita. |
| **Rust çekirdeği** | `core/` | NMEA çözümleyici, bağımsız ve testli. |

## Hemen kullan
```
python3 scripts/make_content.py && python3 scripts/build_standalone.py
# sonra standalone/index.html dosyasını aç, ve bir USB belleğe/telefona kopyala
```

## Masaüstü uygulamasını derleme
Gereken: Node 20+, Rust, Python 3. Linux'ta `libwebkit2gtk-4.1-dev libudev-dev`.
```
npm install
npx tauri icon icon-source.png     # 1024x1024 PNG ile simgeleri üretir
npx tauri dev                      # geliştirme
npx tauri build                    # kurulum paketi (.dmg/.msi/.deb/.AppImage)
```