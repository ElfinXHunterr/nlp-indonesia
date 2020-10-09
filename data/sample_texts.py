"""Dataset teks Bahasa Indonesia untuk contoh NLP."""

ULASAN_PRODUK = [
    {"teks": "Produk ini sangat bagus! Kualitasnya premium dan pengirimannya cepat. Puas banget!", "label": "positif"},
    {"teks": "Kecewa banget. Barang datang rusak dan penjual tidak mau refund. Sangat mengecewakan.", "label": "negatif"},
    {"teks": "Lumayan lah untuk harganya. Tidak terlalu bagus tapi juga tidak jelek. Biasa aja.", "label": "netral"},
    {"teks": "Mantap! Sesuai deskripsi, cepat sampai, packaging aman. Recommended seller!", "label": "positif"},
    {"teks": "Bahan tipis banget, tidak sesuai foto. Minta ganti tapi lambat direspons.", "label": "negatif"},
    {"teks": "Oke sih, fungsinya sesuai. Harga agak mahal tapi kualitas sepadan.", "label": "netral"},
]

BERITA = [
    {
        "judul": "Bank Indonesia Naikkan Suku Bunga Acuan",
        "teks": "Bank Indonesia (BI) memutuskan menaikkan suku bunga acuan BI Rate sebesar 25 basis poin menjadi 6,25 persen. Keputusan ini diambil dalam Rapat Dewan Gubernur (RDG) untuk menjaga stabilitas nilai tukar rupiah.",
        "kategori": "ekonomi",
    },
    {
        "judul": "Timnas Indonesia Lolos Piala Dunia",
        "teks": "Timnas Indonesia berhasil lolos ke putaran final Piala Dunia setelah mengalahkan Malaysia 3-1 dalam pertandingan playoff. Gol dicetak oleh Elkan Baggott, Marselino Ferdinan, dan Witan Sulaeman.",
        "kategori": "olahraga",
    },
    {
        "judul": "Startup AI Lokal Raih Pendanaan Rp 500 Miliar",
        "teks": "Startup kecerdasan buatan asal Indonesia, TechAI, berhasil meraih pendanaan Seri B sebesar Rp 500 miliar dari investor global. Dana ini akan digunakan untuk ekspansi ke pasar Asia Tenggara.",
        "kategori": "teknologi",
    },
    {
        "judul": "Cuaca Ekstrem Landa Beberapa Wilayah Indonesia",
        "teks": "BMKG memperingatkan adanya cuaca ekstrem di beberapa wilayah Indonesia dalam sepekan ke depan. Hujan deras disertai angin kencang diperkirakan melanda Jawa, Bali, dan Kalimantan.",
        "kategori": "cuaca",
    },
]

ARTIKEL_PANJANG = """
Kecerdasan buatan (Artificial Intelligence/AI) telah menjadi salah satu teknologi paling transformatif
di abad ke-21. Dari asisten virtual di smartphone hingga sistem rekomendasi di platform streaming,
AI kini hadir di hampir setiap aspek kehidupan modern.

Di Indonesia, perkembangan AI semakin pesat. Pemerintah telah menetapkan Strategi Nasional AI
sebagai panduan pengembangan teknologi ini di tanah air. Berbagai startup AI bermunculan, mulai
dari yang bergerak di bidang healthcare, fintech, hingga edtech.

Namun, perkembangan pesat ini juga membawa tantangan. Isu etika AI, privasi data, dan dampak
terhadap ketenagakerjaan menjadi perhatian banyak pihak. Para ahli menekankan pentingnya literasi
digital masyarakat agar bisa memanfaatkan AI secara optimal sambil menghindari risikonya.

Ke depan, kolaborasi antara pemerintah, industri, dan akademisi akan menjadi kunci untuk memastikan
Indonesia dapat memaksimalkan manfaat AI sekaligus menghadapi tantangannya dengan bijak.
"""

KALIMAT_NER = [
    "Budi Santoso, CEO PT TechIndo yang berkantor di Jakarta, menghadiri konferensi AI di Singapura pada Senin lalu.",
    "Presiden Joko Widodo meresmikan Pusat Data Nasional di Cikarang, Bekasi, bernilai Rp 27 triliun.",
    "Startup GoTech yang didirikan oleh Sarah Chen pada 2021 berhasil meraih pendanaan dari Sequoia Capital.",
    "Dr. Rina Wulandari dari Universitas Indonesia mempresentasikan penelitiannya di konferensi IEEE di Tokyo.",
]
