# ItchPlay
Overlay di atas [Winlator-Ludashi](https://github.com/StevenMXZ/Winlator-Ludashi) (GPL-3.0; Wine, Box64/FEXCore, DXVK, Turnip).

## Build
1. Buat repo GitHub baru, unggah seluruh isi folder ini (termasuk `.github`).
2. Tab Actions > Build ItchPlay APK > Run workflow.
3. Unduh artifact `ItchPlay`, pasang APK-nya.

Agar update bisa menimpa versi lama, isi secrets `KEYSTORE_B64` (file PKCS12 dalam base64, alias `upstream`) dan `KEYSTORE_PASSWORD`.
Package ID: `com.ludashi.benchmark` (bentrok dengan aplikasi benchmark Ludashi asli).

## Pakai
1. Buka pertama kali, tunggu instalasi sistem, buat satu container. Buka ulang: library itch.io muncul.
2. Masuk itch.io, unduh build Windows. Installer/EXE lokal dijalankan lewat file manager di container.

## Titik awal POCO F4 (belum diuji, sesuaikan per game)
- 2D: 1280x720, WineD3D atau DXVK, preset Box64 Compatibility/Intermediate.
- 3D: 960x544 atau 1280x720, Turnip + DXVK, preset Performance, batas 30/45/60 FPS.
- Controller: pasangkan lewat Bluetooth Android, atur di Input Controls.
