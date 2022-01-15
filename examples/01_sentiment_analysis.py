"""
01 - Sentiment Analysis Bahasa Indonesia
Analisis sentimen teks Indonesia: positif, negatif, netral.
"""

import os
import json
from openai import OpenAI
from dotenv import load_dotenv
import sys
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from data.sample_texts import ULASAN_PRODUK

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
MODEL = os.getenv("OPENAI_MODEL", "gpt-4")


def analisis_sentimen_sederhana(teks: str) -> str:
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "Klasifikasi sentimen teks Bahasa Indonesia. Jawab hanya: POSITIF, NEGATIF, atau NETRAL."},
            {"role": "user", "content": teks},
        ],
        temperature=0,
    )
    return response.choices[0].message.content.strip()


def analisis_sentimen_detail(teks: str) -> dict:
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": """Analisis sentimen teks Bahasa Indonesia secara detail.
Kembalikan JSON:
{
  "label": "POSITIF/NEGATIF/NETRAL",
  "skor_kepercayaan": 0.0-1.0,
  "emosi_dominan": "senang/marah/sedih/kecewa/puas/netral",
  "aspek": [{"aspek": "nama", "sentimen": "positif/negatif/netral"}],
  "kata_kunci": ["kata kunci sentimen"],
  "penjelasan": "alasan singkat"
}"""
            },
            {"role": "user", "content": teks},
        ],
        response_format={"type": "json_object"},
        temperature=0,
    )
    return json.loads(response.choices[0].message.content)


def batch_sentiment(teks_list: list[str]) -> list[dict]:
    """Analisis sentimen batch — lebih efisien untuk banyak teks."""
    items = "\n".join([f"{i+1}. {t}" for i, t in enumerate(teks_list)])
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": 'Analisis sentimen setiap teks. Return JSON array: [{"index": 1, "label": "POSITIF/NEGATIF/NETRAL", "skor": 0.0-1.0}]',
            },
            {"role": "user", "content": items},
        ],
        response_format={"type": "json_object"},
        temperature=0,
    )
    data = json.loads(response.choices[0].message.content)
    return data.get("results", data) if isinstance(data, dict) else data


if __name__ == "__main__":
    print("=== Analisis Sederhana ===")
    for item in ULASAN_PRODUK[:3]:
        hasil = analisis_sentimen_sederhana(item["teks"])
        benar = "✓" if hasil.lower() == item["label"] else "✗"
        print(f"  {benar} [{hasil}] {item['teks'][:50]}...")

    print("\n=== Analisis Detail ===")
    teks_contoh = "Produknya oke, tapi pengiriman sangat lambat dan packaging kurang aman. Harga sebanding dengan kualitas."
    hasil = analisis_sentimen_detail(teks_contoh)
    print(json.dumps(hasil, indent=2, ensure_ascii=False))
