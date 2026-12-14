# 🎨 OutlineChroma Horizon — Open-Source Android Icon Pack

![OutlineChroma Horizon Cover](assets/cover-16x9.png)

**OutlineChroma Horizon** is a clean, high-contrast **AMOLED linear icon pack** for Android featuring **219 handcrafted vector SVG icons** (`#6E7075` linear outlines + `#E05555` coral/crimson chroma accents), an exclusive AMOLED wallpaper, and a zero-Gradle Python APK build pipeline.

---

## ✨ Features

- **219 Custom Vector Icons (`icons/svg/`):** Crisp geometric outlines with vibrant coral accents engineered for pure black AMOLED screens.
- **Universal Launcher Support:** Compatible with **Niagara Launcher**, **Nova Launcher**, **Lawnchair**, **Smart Launcher**, **Hyperion**, and any standard `appfilter.xml` Android launcher.
- **Included AMOLED Wallpaper:** `wallpapers/amoled_chroma_highway_1080x2400.png`.
- **Reproducible Python Build Pipeline:** Compiles SVGs → PNGs → `aapt2` → `zipalign` → `apksigner` (`src/build_chroma_pack.py`) with zero Gradle bloat and environment-based signing.

---

## 📥 Download & Install (Android)

1. Download the latest APK from **[GitHub Releases](https://github.com/abraaoxlucas45-hue/outlinechroma-horizon/releases/latest)** (or directly from [`releases/OutlineChroma_Horizon_v2.2.0.apk`](releases/OutlineChroma_Horizon_v2.2.0.apk), checksum in [`releases/SHA256SUMS.txt`](releases/SHA256SUMS.txt)).
2. Install the APK on your Android device (allow unknown sources if prompted).
3. Open your launcher settings (e.g. *Niagara Settings → Look → Icon Pack*) and select **OutlineChroma Horizon**.

---

## 🛠️ Building from Source

```bash
export ANDROID_BUILD_TOOLS=/path/to/android-sdk/build-tools/34.0.0
export ANDROID_JAR=/path/to/android-sdk/platforms/android-34/android.jar
export KEYSTORE_PATH=/path/to/your_release.jks
export KEYSTORE_ALIAS=your_alias
export KEYSTORE_PASS=your_keystore_password

python3 src/build_chroma_pack.py
```

---

## ☕ Supporter Editions & Donations

OutlineChroma Horizon (**Coral Edition**) is **100% free and open-source**.

Want exclusive color editions with all **219 icons** (each with a separate package ID so you can keep them installed side-by-side)? Grab the ready-to-install APKs on my **Ko-fi Shop** to directly support future icon updates:

| 🔵 OutlineChroma Royal (`#3B82F6`) | 🖤 OutlineChroma Noir (`#111215`) |
|---|---|
| ![OutlineChroma Royal Blue Preview](assets/preview-royal.png) | ![OutlineChroma Noir Preview](assets/preview-noir.png) |
| High-contrast Royal Blue for AMOLED dark setups | Ultra-minimalist Pure Black for light/pastel setups |

👉 **[Get Royal & Noir Editions on Ko-fi Shop](https://ko-fi.com/abraaolucas/shop)**

Or buy me a coffee to support ongoing open-source updates:

[![ko-fi](https://ko-fi.com/img/githubbutton_sm.svg)](https://ko-fi.com/abraaolucas)

---

## 📄 Dual License

- **Build scripts & source code (`src/`):** Licensed under the **MIT License**.
- **Icon artwork, SVGs & wallpapers (`icons/`, `assets/`, `wallpapers/`):** Licensed under **Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0)** — free to use, share, and remix with attribution, **non-commercial use only** (not permitted for paid redistribution on app stores without permission).

See [LICENSE](LICENSE) for full details.
