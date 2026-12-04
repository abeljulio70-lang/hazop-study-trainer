# HAZOP Study Trainer

Aplikasi web interaktif berbasis **Python & Streamlit** untuk latihan studi **HAZOP (Hazard and Operability Study)** pada sistem proses kimia.

## Fitur Utama
- **3 Studi Kasus Proses Kimia:** CSTR Exothermic Reactor (R-101), Gasoline Storage Tank (T-201), dan Shell-and-Tube Heat Exchanger (E-301).
- **Profil Proses Lengkap:** Deskripsi proses, parameter operasi normal, daftar safeguard P&ID, dan diagram skematik SVG.
- **Generator Skenario Deviation Acak:** Kombinasi Guide Word (`No`, `More`, `Less`, `Reverse`) × Parameter (`Flow`, `Pressure`, `Temperature`, `Level`).
- **Evaluasi & Deteksi Kesalahan Logika:** Menilai jawaban pada *Causes*, *Consequences (unmitigated)*, *Existing Safeguards*, dan *Recommendations*, serta mendeteksi kesalahan logika seperti memasukkan *safeguard* ke dalam *consequence*.

## Menjalankan Secara Lokal
```bash
pip install -r requirements.txt
streamlit run app.py
```
