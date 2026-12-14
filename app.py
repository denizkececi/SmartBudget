import streamlit as st
import pandas as pd
import database

st.set_page_config(page_title="SmartBudget", page_icon="💰")

database.tablo_olustur()

st.title("SmartBudget")
st.write("Gelir ve gider takip uygulaması")


st.header("Yeni İşlem")

aciklama = st.text_input("İşlem açıklaması")
tutar = st.number_input("Tutar (TL)", min_value=0.0, step=10.0)
tur = st.selectbox("İşlem türü", ["Gelir", "Gider"])

if tur == "Gelir":
    kategoriler = ["Burs", "Maaş", "Ek gelir", "Diğer"]
else:
    kategoriler = ["Yemek", "Ulaşım", "Alışveriş", "Eğlence", "Fatura", "Eğitim", "Diğer"]

kategori = st.selectbox("Kategori", kategoriler)
tarih = st.date_input("Tarih")

if st.button("İşlemi Kaydet"):
    if aciklama.strip() != "" and tutar > 0:
        database.islem_ekle(aciklama.strip(), tutar, kategori, tur, str(tarih))
        st.success("İşlem kaydedildi.")
        st.rerun()
    else:
        st.warning("Lütfen bilgileri eksiksiz gir.")

st.divider()


islemler = database.islemleri_getir()

gelir = sum(i["tutar"] for i in islemler if i["tur"] == "Gelir")
gider = sum(i["tutar"] for i in islemler if i["tur"] == "Gider")
bakiye = gelir - gider

st.header("Genel Durum")

col1, col2, col3 = st.columns(3)
col1.metric("Toplam gelir", f"{gelir:,.2f} TL")
col2.metric("Toplam gider", f"{gider:,.2f} TL")
col3.metric("Kalan para", f"{bakiye:,.2f} TL")

st.divider()


st.header("İşlem Geçmişi")

if islemler:
    df = pd.DataFrame([dict(i) for i in islemler])
    df = df.rename(columns={
        "id": "ID",
        "aciklama": "Açıklama",
        "tutar": "Tutar (TL)",
        "kategori": "Kategori",
        "tur": "Tür",
        "tarih": "Tarih",
    })
    st.dataframe(df, hide_index=True, use_container_width=True)
else:
    st.write("Henüz işlem kaydı bulunmuyor.")

st.divider()

st.header("İşlem Sil")

silinecek_id = st.number_input(
    "Silmek istediğin işlemin ID numarası",
    min_value=1,
    step=1
)

if st.button("İşlemi Sil"):
    database.islem_sil(int(silinecek_id))
    st.success("İşlem silindi.")
    st.rerun()

st.divider()

st.header("Aylık Harcama Analizi")

aylik_giderler = {}

for islem in islemler:
    if islem["tur"] == "Gider":
        ay = islem["tarih"][:7]  # örn: 2026-12
        aylik_giderler[ay] = aylik_giderler.get(ay, 0) + islem["tutar"]

if aylik_giderler:
    st.write("Aylara göre toplam giderler")
    st.bar_chart(pd.Series(aylik_giderler).sort_index())
else:
    st.write("Henüz gider kaydı bulunmuyor.")

st.divider()

st.write("SmartBudget - Kişisel Bütçe Takip Uygulaması | DENİZ KEÇECİ")