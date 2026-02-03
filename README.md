# 🎬 YouTube Insight AI

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.31.0-red)
![Gemini AI](https://img.shields.io/badge/AI-Google%20Gemini-green)

Aplikasi web cerdas yang bisa "nontonin" video YouTube buat kamu! Masukkan link video, dan AI akan membuatkan ringkasan, poin-poin penting, hingga analisa sentimen hanya dalam hitungan detik.

**Project ini dibuat untuk Portofolio Data Processing & AI Integration.**

## 🌟 Fitur Unggulan

* **⚡ Ringkasan Kilat:** Mengubah video durasi 1 jam menjadi bacaan 1 menit.
* **📝 Transkrip Otomatis:** Mengambil subtitle (CC) dari YouTube secara realtime.
* **🧠 Analisa Mendalam:**
    * **Inti Video:** Penjelasan padat tentang topik.
    * **Key Points:** 5-7 poin penting.
    * **Sentiment Analysis:** Mendeteksi mood pembicara (Marah/Senang/Edukatif).
    * **Quote of the Day:** Mengutip kalimat terbaik dari video.
* **🎨 UI Modern:** Tampilan Card Style yang rapi dengan Thumbnail HD.

## 🛠️ Teknologi yang Digunakan

* **[Streamlit](https://streamlit.io/):** Framework Frontend Web.
* **[Google Gemini API](https://ai.google.dev/):** Otak AI untuk summarization.
* **[YouTube Transcript API](https://pypi.org/project/youtube-transcript-api/):** Library untuk mengambil subtitle video.

## 🚀 Cara Menjalankan di Laptop (Local)

1.  **Clone Repository:**
    ```bash
    git clone [https://github.com/farhanputrabungamayang/youtube-insight-ai.git](https://github.com/farhanputrabungamayang/youtube-insight-ai.git)
    cd NAMA_REPO
    ```

2.  **Install Library:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Setup API Key:**
    * Buat folder `.streamlit` di dalam folder project.
    * Buat file `secrets.toml` di dalamnya.
    * Isi dengan API Key Google Gemini:
        ```toml
        GOOGLE_API_KEY = "MASUKKAN_API_KEY_DISINI"
        ```

4.  **Jalankan Aplikasi:**
    ```bash
    streamlit run app.py
    ```

## ⚠️ Catatan Penting (Limitations)

Aplikasi ini bekerja dengan cara membaca **Closed Caption (CC) / Subtitle** dari YouTube.
* ✅ **Berhasil:** Video Podcast, Tutorial, Berita, TED Talks (yang ada CC-nya).
* ❌ **Gagal:** Video Musik, Video lama tanpa CC, atau Video Short tanpa narasi.

---
Dibuat dengan ❤️ oleh Farhan
