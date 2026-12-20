# Narator TTS & Auto-Mixer (Termux CLI)

Aplikasi terminal (CLI) berbasis Python untuk mengubah teks naskah menjadi audio narasi **`.mp3`** menggunakan **`edge-tts`** (gratis, tanpa API Key) maupun **API TTS / Voice Cloning kustom**, lengkap dengan sisipan efek suara (`[SFX]`), jeda hening (`[JEDA:detik]`), filter karakter suara, serta pencampuran musik latar (**BGM**) dengan ***auto-ducking*** via `ffmpeg`.

---

## Fitur Utama

* **Pembuatan Narasi Gratis (`edge-tts`):** Mendukung filter bahasa Indonesia (`id-`), Inggris (`en-`), semua bahasa, atau input ID suara manual, lengkap dengan preset kecepatan dan *pitch* (Normal, Narator Energik / Cepat, Kartun / Ceria, atau Kustom).
* **Dukungan API TTS / Voice Cloning Kustom:** Terhubung ke endpoint REST API (`POST`) pilihan sendiri dengan pilihan header `Authorization: Bearer`, `xi-api-key`, atau header kustom, serta `model_id` opsional.
* **Mix Suara Jadi (Rekaman / Clone Eksternal):** Mengolah file suara jadi (`.mp3`, `.wav`, `.m4a`) langsung dengan filter karakter suara dan BGM.
* **Tag Naskah Interaktif:** Mendukung tag `[SFX]` untuk menyisipkan efek suara dan `[JEDA:detik]` (rentang `0.05` – `30.0` detik) untuk mengatur ritme antar kalimat.
* **Pemecahan Teks Panjang Otomatis:** Paragraf panjang otomatis dipecah per kalimat/kata (maksimal 900 karakter per segmen) agar proses TTS tidak gagal.
* **Filter Karakter Suara (`ffmpeg`):**
  * Normal (tidak diubah)
  * Narator Energik / Muda (`Pitch 1.08x`, `Tempo 1.06x`)
  * Gaya Kartun / Jenaka (`Pitch 1.16x`, `Tempo 1.08x`)
  * Berat / Dramatis (`Pitch 0.90x`, `Tempo 0.98x`)
  * Kustom (atur *pitch* & tempo manual, disarankan `0.7` – `1.5`)
  * Kompresor + *limiter* opsional agar vokal lebih padat dan jelas.
* **Auto-Mixing BGM & Auto-Ducking:** Mendukung file BGM `.mp3`, `.wav`, atau `.m4a` (otomatis di-*loop*), pengaturan volume (`2%` – `100%`, default `18%`), *auto-ducking* (`sidechaincompress`) agar musik mengecil saat narator berbicara, serta tambahan ekor BGM (`0` – `10` detik, default `2.0` detik) lengkap dengan *fade-out*.
* **Output Seragam:** Seluruh hasil dirender ke format `.mp3` (192 kbps, 44.1 kHz) ke folder otomatis `/storage/emulated/0/Download/Narator_TTS` (fallback ke `~/Narator_TTS`) atau folder manual.

---

## Persyaratan Sistem

* **Perangkat:** Android dengan aplikasi [Termux](https://github.com/termux/termux-app/releases) (disarankan versi GitHub atau F-Droid).
* **Python:** Versi **3.14** *(wajib cocok dengan modul biner `narator_tts
.cpython-314-aarch64-linux-android.so`)*.
* **Paket Sistem:** `python`, `git`, dan `ffmpeg` (sudah mencakup `ffprobe`).
* **Pustaka Python:** `edge-tts` dan `requests`.
* **Koneksi Internet:** Dibutuhkan untuk Menu 1 (`edge-tts`), Menu 2 (API kustom), dan Menu 4 (melihat daftar suara); Menu 3 (Mix Suara Jadi) berjalan 100% *offline*.

---

## Cara Install Lengkap (Termux Baru)

Jalankan perintah berikut secara berurutan di Termux (aman untuk perangkat yang belum pernah menginstal modul apa pun):

### 1. Update Termux & instal paket sistem
```bash
cd ~
pkg update && pkg upgrade -y
pkg install python git ffmpeg -y
```
*(Paket `ffmpeg` sudah membawa `ffprobe` yang diperlukan untuk memproses efek suara, BGM, dan membaca durasi audio.)*

### 2. Instal library Python yang dibutuhkan
```bash
pip install edge-tts requests
```

### 3. Aktifkan izin penyimpanan Android
```bash
termux-setup-storage
```
Tekan **Izinkan / Allow** pada popup izin di layar HP agar program dapat membaca file input (`.txt`, SFX, BGM, rekaman) dan menyimpan hasil `.mp3` ke folder `Download/Narator_TTS`.

### 4. Clone repository dari GitHub
```bash
cd ~
git clone https://github.com/RaprisXD/Narator-TTS
cd Narator-TTS
```

---

## Cara Menjalankan

```bash
cd ~/Narator-TTS
python narator_tts.py
```

Atau langsung dari direktori mana saja di Termux:

```bash
cd ~/Narator-TTS && python narator_tts.py
```

---

## Daftar Menu Utama

1. **Buat Narasi Gratis (`edge-tts`) + SFX & BGM** — Pilih suara neural `edge-tts`, atur gaya bicara, sisip `[SFX]`/`[JEDA:...]`, tambah efek `ffmpeg`, dan campur BGM.
2. **Buat Narasi via API TTS / Voice Clone Kustom** — Gunakan REST API pihak ketiga yang mengembalikan file audio biner langsung.
3. **Mix Suara Jadi (Clone/Rekaman) + Efek & BGM** — Proses file suara jadi (`.mp3`/`.wav`/`.m4a`) tanpa sintesis TTS.
4. **Lihat Daftar Suara `edge-tts` (`id` / `en`)** — Menampilkan seluruh suara Indonesia (`id-`) dan hingga 25 suara Inggris (`en-`) teratas.
5. **Hapus Konfigurasi API Tersimpan** — Menghapus file `~/.tts_api_config.json`.
0. **Keluar**

---

## Format Tag Naskah (`[SFX]` & `[JEDA:...]`)

Pada Menu 1 dan Menu 2, Anda bisa memasukkan naskah dari file `.txt` atau menempelkannya langsung di terminal (ketik `SELESAI` di baris baru). Tag berikut dapat diselipkan langsung di dalam naskah:

```text
Di kota ini semua orang pergi pesta kecuali aku.
[SFX]
[JEDA:0.3]
Tiap malam selalu ada pesta di mana-mana!
[SFX]
```

* **`[SFX]`** — Menyisipkan file efek suara (`.mp3`/`.wav`) yang Anda pilih di awal proses (satu file SFX yang sama digunakan untuk setiap tag `[SFX]` dalam satu naskah).
* **`[JEDA:detik]`** — Menyisipkan keheningan sesuai durasi dalam detik (contoh `[JEDA:0.5]` atau `[JEDA:1.5]`; otomatis dibatasi antara `0.05` hingga `30.0` detik).

---

## Pengaturan API TTS / Voice Cloning (Opsional - Menu 2)

Saat memilih **Menu 2** pertama kali, program akan meminta data sesuai dokumentasi resmi penyedia API Anda:

* **Endpoint POST URL** (sertakan Voice ID di URL jika diminta penyedia)
* **Format Header API Key:** `Authorization: Bearer <API_KEY>`, `xi-api-key: <API_KEY>`, atau nama header kustom
* **API Key**
* **Model ID** *(opsional, boleh dikosongkan)*

Jika Anda menjawab **`y`** saat ditanya simpan konfigurasi, pengaturan akan tersimpan di `~/.tts_api_config.json`.

> **Catatan API:** Program mengirim *payload* JSON `{"text": "...", "model_id": "..."}` dengan header `Accept: audio/mpeg` dan mengharapkan balasan langsung berupa **file audio biner**, bukan JSON berisi tautan unduhan. Jangan pernah membagikan atau mengunggah file `~/.tts_api_config.json` ke GitHub publik karena berisi `api_key` Anda.

---

## Tips Pemilihan Suara & Efek

* Di **Menu 1**, daftar suara menampilkan maksimal **40 suara teratas** per filter bahasa. Untuk melihat seluruh daftar suara yang tersedia (termasuk suara di luar 40 teratas), jalankan:
  ```bash
  edge-tts --list-voices
  ```
  Lalu masukkan ID suaranya lewat opsi **`4. Ketik ID Suara Manual`**.
* Jika *pitch* sudah dinaikkan di pengaturan awal `edge-tts`, biarkan efek `ffmpeg` di opsi **`1. Normal`** agar suara tidak terdengar terlalu melengking. Tetap aktifkan kompresor (`y`) agar vokal jelas di atas BGM.

---

## Update Script

Untuk mengambil pembaruan terbaru dari GitHub:

```bash
cd ~/Narator-TTS
git pull
```

---

## Struktur File

```text
Narator-TTS/
├── narator_tts.py    # Skrip utama TTS & Auto-Mixer
└── README.md         # Dokumentasi instalasi & pemakaian
```

---

## Troubleshooting

* **`ffmpeg / ffprobe tidak ditemukan`:**
  Instal `ffmpeg` dengan perintah `pkg install ffmpeg -y`.
* **`'edge-tts' belum terpasang` atau gagal menginstal dependensi:**
  Jalankan `pip install --upgrade pip && pip install edge-tts requests`. Pastikan koneksi internet aktif saat menginstal dan saat menjalankan Menu 1 atau Menu 4.
* **File teks / SFX / BGM tidak ditemukan atau output tersimpan di `~/Narator_TTS`:**
  Jalankan `termux-setup-storage`, tekan **Izinkan / Allow**, dan pastikan *path* file benar (skrip otomatis membersihkan tanda kutip, `file://`, spasi *escape* `\ `, dan simbol `~/`).
* **`Respons bukan audio` di Menu 2:**
  Pastikan *endpoint* API yang dimasukkan memang langsung mengembalikan *stream* audio (misalnya `audio/mpeg`), bukan respons JSON berisi URL atau pesan galat.

---

<img width="1080" height="2400" alt="1000424011" src="https://github.com/user-attachments/assets/35526e8e-db00-4026-896e-1e71577efeac" />
<img width="1080" height="2400" alt="1000424010" src="https://github.com/user-attachments/assets/287bd77b-f5f1-446d-bbf5-0a912fba9135" />
