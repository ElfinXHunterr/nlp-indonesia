"""
04 - Text Summarization Bahasa Indonesia
Berbagai teknik merangkum teks Indonesia.
"""

import os
import json
from openai import OpenAI
from dotenv import load_dotenv
import sys
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from data.sample_texts import ARTIKEL_PANJANG

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
MODEL = os.getenv("OPENAI_MODEL", "gpt-4")


def ringkas_singkat(teks: str, maks_kalimat: int = 2) -> str:
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": f"Rangkum teks berikut dalam maksimal {maks_kalimat} kalimat dalam Bahasa Indonesia."},
            {"role": "user", "content": teks},
        ],
        temperature=0.3,
    )
    return response.choices[0].message.content


def ringkas_bullet_points(teks: str, n_poin: int = 5) -> list[str]:
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": f"Rangkum teks dalam {n_poin} poin utama format bullet point. Return JSON array of strings.",
            },
            {"role": "user", "content": teks},
        ],
        response_format={"type": "json_object"},
        temperature=0.3,
    )
    data = json.loads(response.choices[0].message.content)
    return data.get("poin", data.get("points", []))


def ringkas_multi_level(teks: str) -> dict:
    """Ringkasan dalam 3 level: 1 kalimat, 3 kalimat, poin-poin."""
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": """Buat ringkasan teks dalam tiga level.
Return JSON: {
  "tldr": "1 kalimat",
  "ringkasan": "3 kalimat",
  "poin_penting": ["5 poin"],
  "kata_kunci": ["5 kata kunci"]
}""",
            },
            {"role": "user", "content": teks},
        ],
        response_format={"type": "json_object"},
        temperature=0.3,
    )
    return json.loads(response.choices[0].message.content)


def ringkas_dengan_gaya(teks: str, gaya: str = "formal") -> str:
    """Ringkasan dengan gaya bahasa tertentu."""
    gaya_prompt = {
        "formal": "gaya bahasa formal dan profesional",
        "santai": "gaya bahasa santai dan mudah dipahami",
        "anak": "gaya bahasa sederhana untuk anak-anak",
        "akademik": "gaya bahasa akademik dengan struktur ilmiah",
    }
    instruksi = gaya_prompt.get(gaya, gaya_prompt["formal"])
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": f"Rangkum teks dengan {instruksi} dalam 2-3 kalimat."},
            {"role": "user", "content": teks},
        ],
        temperature=0.5,
    )
    return response.choices[0].message.content


if __name__ == "__main__":
    teks = ARTIKEL_PANJANG.strip()

    print("=== Ringkasan Singkat ===")
    print(ringkas_singkat(teks, 2))

    print("\n=== Bullet Points ===")
    poin = ringkas_bullet_points(teks, 4)
    for i, p in enumerate(poin, 1):
        print(f"  {i}. {p}")

    print("\n=== Multi-Level Summary ===")
    result = ringkas_multi_level(teks)
    print(f"TL;DR: {result.get('tldr', '')}")
    print(f"\nRingkasan: {result.get('ringkasan', '')}")
    print(f"\nKata Kunci: {', '.join(result.get('kata_kunci', []))}")

    print("\n=== Gaya Santai ===")
    print(ringkas_dengan_gaya(teks, "santai"))
