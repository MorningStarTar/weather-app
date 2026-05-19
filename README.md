# Weather API App

Aplikasi cuaca sederhana dengan Python.

## Fitur

- Input nama kota
- Mengambil data cuaca dari OpenWeather API
- Menampilkan suhu, kondisi cuaca, dan kelembapan
- Menggunakan `requests`
- Struktur modular dengan pemisahan logika API dan UI
- Error handling untuk input kosong, jaringan, dan respons API

## Setup

1. Pasang dependency:

```bash
pip install -r requirements.txt
```

2. Set `OPENWEATHER_API_KEY` di environment (atau buat file `.env` di folder project dengan `OPENWEATHER_API_KEY=YOUR_API_KEY`):

Windows (PowerShell):
```powershell
setx OPENWEATHER_API_KEY "YOUR_API_KEY"
```

Atau buat `.env` file:
```text
OPENWEATHER_API_KEY=YOUR_API_KEY
```

3. Install dependency dan jalankan Flask app:

```bash
pip install -r requirements.txt
python run.py
```
