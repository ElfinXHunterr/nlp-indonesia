"""
02 - Text Classification Bahasa Indonesia
Klasifikasi teks berita ke dalam kategori: ekonomi, olahraga, teknologi, dll.
"""

import os
import json
from openai import OpenAI
from dotenv import load_dotenv
import sys
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from data.sample_texts import BERITA

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
MODEL = os.getenv("OPENAI_MODEL", "gpt-4")

KATEGORI = ["ekonomi", "olahraga", "teknologi", "politik", "kesehatan", "pendidikan", "hiburan", "cuaca"]


def klasifikasi_zero_shot(teks: str, kategori: list[str]) -> str:
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": f"Klasifikasi teks berita ke salah satu kategori: {', '.join(kategori)}. Jawab hanya nama kategorinya.",
            },
            {"role": "user", "content": teks},
        ],
        temperature=0,
    )
    return response.choices[0].message.content.strip().lower()


def klasifikasi_multi_label(teks: str) -> dict:
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": f"""Klasifikasi teks ke dalam satu atau lebih kategori: {', '.join(KATEGORI)}.
Return JSON: {{"kategori_utama": "...", "kategori_tambahan": [], "skor": {{"kategori": 0.0-1.0}}, "ringkasan": "..."}}""",
            },
            {"role": "user", "content": teks},
        ],
        response_format={"type": "json_object"},
        temperature=0,
    )
    return json.loads(response.choices[0].message.content)


def klasifikasi_custom(teks: str, kategori_custom: list[str], deskripsi: dict = None) -> dict:
    """Klasifikasi dengan kategori dan deskripsi kustom."""
    kategori_info = "\n".join([
        f"- {k}: {deskripsi.get(k, '')}" for k in kategori_custom
    ]) if deskripsi else "\n".join([f"- {k}" for k in kategori_custom])

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": f"""Klasifikasi teks ke kategori berikut:
{kategori_info}

Return JSON: {{"kategori": "...", "kepercayaan": 0.0-1.0, "alasan": "..."}}""",
            },
            {"role": "user", "content": teks},
        ],
        response_format={"type": "json_object"},
        temperature=0,
    )
    return json.loads(response.choices[0].message.content)


if __name__ == "__main__":
    print("=== Zero-Shot Classification ===")
    for berita in BERITA:
        hasil = klasifikasi_zero_shot(berita["teks"], KATEGORI)
        benar = "✓" if hasil == berita["kategori"] else "✗"
        print(f"  {benar} [{hasil}] {berita['judul']}")

    print("\n=== Multi-label Classification ===")
    teks_kompleks = "Pemerintah mengumumkan kebijakan baru tentang pengembangan AI untuk mendukung pertumbuhan ekonomi digital Indonesia."
    hasil = klasifikasi_multi_label(teks_kompleks)
    print(json.dumps(hasil, indent=2, ensure_ascii=False))

    print("\n=== Custom Category Classification ===")
    kategori_custom = ["BELI", "JUAL", "HOLD"]
    deskripsi = {
        "BELI": "Sinyal positif, harga akan naik",
        "JUAL": "Sinyal negatif, harga akan turun",
        "HOLD": "Netral, tidak ada perubahan signifikan",
    }
    berita_saham = "Saham BBCA naik 3.2% didorong kinerja kuartal yang kuat dan ekspektasi dividen tinggi."
    hasil = klasifikasi_custom(berita_saham, kategori_custom, deskripsi)
    print(json.dumps(hasil, indent=2, ensure_ascii=False))
