import streamlit as st
import requests
from requests.exceptions import HTTPError

def fetch_data_anime(judul):
    try:
        url = f"https://kitsu.io/api/edge/anime?filter[text]={judul}"
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()
        semua_anime = data['data']
        return semua_anime
    except HTTPError as http_err:
            print(f"HTTP error terjadi: {http_err}")
            return None
    except Exception as err: 
            print(f"Erro jenis lain terjadi: {err}")
            return None

def cari_anime(fetched):
    jumlah = []
    if fetched is None:
        st.write("Gagal fetch, coba lagi nanti")
        return
    else:
        data = fetched
        

    if len(data) == 0:
        st.write("Anime tidak ditemukan.")
        return
    else:   
        st.write("anime ditemukan")
    
    for indeks, animeKe in enumerate(data):
        info = animeKe['attributes']
        
        if info['titles'].get('en') :
                judul_english = info['titles'].get('en')
        else:
                judul_english = "judul tidak tersedia"
                
        if info['posterImage'] :
            if info['posterImage'].get('original') :
                cover_Image = info['posterImage'].get('original')
            else:
                if info['posterImage'].get('medium') :
                    cover_Image = info['posterImage'].get('medium')
                else:
                    if info['posterImage'].get('small') :
                        cover_Image = info['posterImage'].get('small')
                    else:
                        cover_Image = info['posterImage'].get('large')
        else:
            cover_Image = None
        
        if info.get('synopsis'):
            sinopsis = info.get('synopsis')
        else:
            sinopsis = "Sinopsis tidak tersedia"
        
        if info.get('averageRating') is None: 
            rating = "tidak ada rating"
        else:
            rating = info.get('averageRating')
            
        st.write("Hasil ke-", indeks+1)
        jumlah.append(indeks+1)
        
        tampilkan_anime(judul_english, rating, sinopsis, cover_Image)
        
        st.divider()
    
    if len(jumlah) == 0:
        st.write("gajadi")
        return
        
    else:
        terpilih = st.selectbox(f"Mau menampilkan anime hasil ke-", options=["silahkan pilih"] + jumlah)
        if terpilih != "silahkan pilih":
            st.write(f"kamu memilih {terpilih}")
    if terpilih != "silahkan pilih":
        hasil = int(terpilih)
        choice = hasil-1
        elemen = data[choice]
        info_pilihan = elemen['attributes']
        st.write(f"Anda memilih Anime ke-{hasil}")
        if info_pilihan['titles'].get('en') :
            judul_english = info_pilihan['titles'].get('en')
        else:
            judul_english = "judul tidak tersedia"   
        if info_pilihan.get('synopsis'):
            sinopsis = info_pilihan.get('synopsis')
        else:
            sinopsis = "Sinopsis tidak tersedia"   
        if info_pilihan.get('averageRating') is None: 
            rating = "tidak ada rating"
        else:
            rating = info_pilihan.get('averageRating')
        if info['posterImage'] :
                    if info['posterImage'].get('original') :
                        cover_Image = info['posterImage'].get('original')
                    else:
                        if info['posterImage'].get('medium') :
                            cover_Image = info['posterImage'].get('medium')
                        else:
                            if info['posterImage'].get('small') :
                                cover_Image = info['posterImage'].get('small')
                            else:
                                cover_Image = info['posterImage'].get('large')
        else:
            cover_Image = None
    
        tampilkan_anime(judul_english, rating, sinopsis, cover_Image)

    


def tampilkan_anime(judul, rating, sinopsis, C_image) :
    col1, col2 = st.columns(2)
    with col1:
        st.write(f"Judul: {judul}")
        st.write(f"Rating: {rating}")
        st.write(f"Sinopsis: {sinopsis}")
    with col2:
        if C_image is not None:
            st.image(C_image, caption=judul)
        else:
            st.write("Gambar tidak tersedia")





st.title("🎌 Let's go")

col1, = st.columns(1)

with col1:
    text_input = st.text_input(
        "anime apa yang ingin anda cari",
        label_visibility="visible",
        placeholder="Bleach"
    )
    if text_input:
        with st.skeleton(height=200):
            cari_anime(fetch_data_anime(text_input))
        
    
