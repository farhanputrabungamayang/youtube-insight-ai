import streamlit as st
import google.generativeai as genai
from youtube_transcript_api import YouTubeTranscriptApi
from urllib.parse import urlparse, parse_qs
import time

# ==========================================
# 1. KONFIGURASI HALAMAN & CSS
# ==========================================
st.set_page_config(page_title="YouTube Insight Pro", page_icon="🎬", layout="wide")

# Custom CSS biar tombol dan tampilan lebih ganteng
st.markdown("""
<style>
    .stTextInput > label {font-size: 1.2rem; font-weight: bold; color: #FF4B4B;}
    .stButton > button {width: 100%; border-radius: 12px; font-weight: bold; padding: 0.5rem;}
    /* Highlight Card */
    .hasil-box {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 15px;
        border-left: 5px solid #FF4B4B;
        margin-top: 20px;
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# 2. SETUP API KEY
# ==========================================
if "GOOGLE_API_KEY" in st.secrets:
    genai.configure(api_key=st.secrets["GOOGLE_API_KEY"])
    model = genai.GenerativeModel('gemini-flash-latest')
else:
    st.error("⚠️ API Key belum disetting. Cek secrets.toml!")
    st.stop()

# ==========================================
# 3. FUNGSI BANTUAN
# ==========================================
def ambil_video_id(url):
    """Ambil ID dari link YouTube (Support short link & full link)"""
    query = urlparse(url)
    if query.hostname == 'youtu.be':
        return query.path[1:]
    if query.hostname in ('www.youtube.com', 'youtube.com'):
        if query.path == '/watch':
            p = parse_qs(query.query)
            return p['v'][0]
    return None

def ambil_transkrip(video_id):
    """Sedot subtitle"""
    try:
        transcript_list = YouTubeTranscriptApi.get_transcript(video_id, languages=['id', 'en'])
        text_data = " ".join([t['text'] for t in transcript_list])
        return text_data
    except: return None

def ringkas_video(teks_transkrip):
    """Prompt AI yang sudah dipoles"""
    prompt = f"""
    Kamu adalah Content Analis Profesional. Tugasmu membedah video ini.
    
    TRANSKRIP:
    {teks_transkrip}
    
    OUTPUT FORMAT (Gunakan Markdown yang rapi):
    
    ## 🎯 Inti Video
    (Jelaskan dalam 2 kalimat padat)
    
    ## 🔑 5 Poin Kunci
    * (Poin 1 - Berikan emoji yang relevan)
    * (Poin 2)
    * ...
    
    ## 🎭 Mood & Sentimen
    (Jelaskan apakah speaker marah/senang/edukatif, dsb)
    
    ## 💬 Quote of the Day
    > "Kutip satu kalimat paling berdampak dari video ini"
    
    ---
    *Saran Tindakan:* (Apa yang harus penonton lakukan setelah tau info ini?)
    """
    response = model.generate_content(prompt)
    return response.text

# ==========================================
# 4. HEADER & INPUT
# ==========================================
st.title("🎬 YouTube Insight AI")
st.caption("Curi ilmu dari video 1 jam hanya dalam 10 detik.")
st.divider()

col_input, col_info = st.columns([2, 1])

with col_input:
    url_video = st.text_input("🔗 Paste Link YouTube:", placeholder="https://youtube.com/watch?v=...")

with col_info:
    st.info("💡 **Tips:** Pastikan video punya CC/Subtitle (Closed Caption). Video musik/jadul seringkali gagal.")

# ==========================================
# 5. LOGIKA UTAMA
# ==========================================
if url_video:
    video_id = ambil_video_id(url_video)
    
    if video_id:
        # Layout 2 Kolom: Kiri (Thumbnail), Kanan (Hasil)
        col_kiri, col_kanan = st.columns([1, 2])
        
        with col_kiri:
            # Tampilkan Thumbnail HD
            st.image(f"https://img.youtube.com/vi/{video_id}/maxresdefault.jpg", use_container_width=True)
            
            # Tombol Aksi
            if st.button("🚀 ANALISA SEKARANG", type="primary"):
                st.session_state['sedang_proses'] = True
            
            # Expander Transkrip (Opsional)
            with st.expander("📜 Intip Transkrip Asli"):
                st.session_state['show_transkrip'] = True

        with col_kanan:
            if st.session_state.get('sedang_proses'):
                with st.status("🔍 Sedang bekerja...", expanded=True) as status:
                    st.write("📡 Menghubungi server YouTube...")
                    teks = ambil_transkrip(video_id)
                    
                    if teks:
                        st.write("🧠 Membaca transkrip...")
                        time.sleep(1) # Efek dramatis dikit
                        
                        st.write("✨ Menulis ringkasan...")
                        hasil = ringkas_video(teks)
                        
                        status.update(label="✅ Selesai!", state="complete", expanded=False)
                        
                        # Tampilkan Hasil di dalam Container Rapi
                        with st.container(border=True):
                            st.markdown(hasil)
                    else:
                        status.update(label="❌ Gagal", state="error")
                        st.error("Tidak ditemukan subtitle di video ini. Coba video lain yang ada tombol [CC]-nya.")
                
                # Reset state biar gak looping
                st.session_state['sedang_proses'] = False

            # Logika nampilin transkrip kalau user minta
            if st.session_state.get('show_transkrip') and 'teks' in locals() and teks:
                 st.text_area("Teks Mentah", teks, height=200)

    else:
        st.warning("⚠️ Link tidak dikenali. Pastikan link YouTube benar.")