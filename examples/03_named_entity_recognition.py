"""
03 - Named Entity Recognition (NER) Bahasa Indonesia
Ekstrak entitas bernama: orang, organisasi, lokasi, tanggal, dll.
"""

import os
import json
from openai import OpenAI
from dotenv import load_dotenv
import sys
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from data.sample_texts import KALIMAT_NER

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
MODEL = os.getenv("OPENAI_MODEL", "gpt-4")


def ner_basic(teks: str) -> dict:
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": """Ekstrak Named Entities dari teks Bahasa Indonesia.
Return JSON: {
  "PERSON": ["nama orang"],
  "ORG": ["organisasi/perusahaan"],
  "LOC": ["lokasi/tempat"],
  "DATE": ["tanggal/waktu"],
  "MONEY": ["nilai uang"],
  "PRODUCT": ["nama produk/merek"]
}""",
            },
            {"role": "user", "content": teks},
        ],
        response_format={"type": "json_object"},
        temperature=0,
    )
    return json.loads(response.choices[0].message.content)


def ner_with_spans(teks: str) -> list[dict]:
    """NER dengan posisi entitas dalam teks."""
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": """Ekstrak Named Entities beserta posisi dan tipe-nya.
Return JSON array: [{"teks": "...", "tipe": "PERSON/ORG/LOC/DATE/MONEY", "konteks": "kalimat sekitar entitas"}]""",
            },
            {"role": "user", "content": teks},
        ],
        response_format={"type": "json_object"},
        temperature=0,
    )
    data = json.loads(response.choices[0].message.content)
    return data.get("entities", [])


def ner_relasi(teks: str) -> list[dict]:
    """Ekstrak relasi antar entitas."""
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": """Ekstrak relasi antar entitas dari teks.
Return JSON: {"entitas": [...], "relasi": [{"subjek": "...", "predikat": "...", "objek": "..."}]}""",
            },
            {"role": "user", "content": teks},
        ],
        response_format={"type": "json_object"},
        temperature=0,
    )
    return json.loads(response.choices[0].message.content)


if __name__ == "__main__":
    print("=== NER Basic ===")
    for kalimat in KALIMAT_NER[:2]:
        print(f"\nTeks: {kalimat}")
        entitas = ner_basic(kalimat)
        for tipe, nilai in entitas.items():
            if nilai:
                print(f"  {tipe}: {nilai}")

    print("\n=== NER dengan Relasi ===")
    kalimat = KALIMAT_NER[0]
    print(f"Teks: {kalimat}")
    relasi = ner_relasi(kalimat)
    print(json.dumps(relasi, indent=2, ensure_ascii=False))
