import sqlite3
from contextlib import closing
from pathlib import Path

DB_YOLU = Path(__file__).resolve().parent / "smartbudget.db"


def baglanti():
    conn = sqlite3.connect(DB_YOLU)
    conn.row_factory = sqlite3.Row  
    return conn


def tablo_olustur():
    with closing(baglanti()) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS islemler (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                aciklama TEXT,
                tutar REAL,
                kategori TEXT,
                tur TEXT,
                tarih TEXT
            )
        """)
        conn.commit()


def islem_ekle(aciklama, tutar, kategori, tur, tarih):
    with closing(baglanti()) as conn:
        conn.execute("""
            INSERT INTO islemler
            (aciklama, tutar, kategori, tur, tarih)
            VALUES (?, ?, ?, ?, ?)
        """, (aciklama, tutar, kategori, tur, tarih))
        conn.commit()


def islemleri_getir():
    with closing(baglanti()) as conn:
        cursor = conn.execute("""
            SELECT * FROM islemler
            ORDER BY tarih DESC, id DESC
        """)
        return cursor.fetchall()


def islem_sil(islem_id):
    with closing(baglanti()) as conn:
        conn.execute("DELETE FROM islemler WHERE id = ?", (islem_id,))
        conn.commit()