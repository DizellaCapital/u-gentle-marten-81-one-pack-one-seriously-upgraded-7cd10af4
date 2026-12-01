"""One Pack, One Seriously Upgraded Bowl - entry program.

Menulis resep upgrade 1 pack mie instan ke entry.txt.
Stdlib-only, deterministik: tanpa random, waktu, atau network.
"""

import os

ENTRY = """PEANUT-GOCHUJANG BOWL (1 PACK)
Kuah: 1 sdm selai kacang, 1 sdt gochujang, 1 sdt kecap asin, 1 sdt minyak wijen, 1/2 jeruk nipis, 1 siung bawang putih, bumbu pack + 350 ml air.
Isi: 1 telur, 80 g tahu dadu, 1 genggam sayur beku, 2 daun bawang iris.
Topping: 1 sdt chilli crisp, 1 sdt wijen sangrai.
Cara: 1. Didihkan 500 ml air, rebus telur 6,5 menit, kupas, belah dua. 2. Rebus mie 3 menit api sedang, tiriskan, sisakan 350 ml airnya. 3. Api kecil, larutkan bumbu pack, selai kacang, gochujang, kecap, bawang putih di air rebusan, aduk 1 menit sampai kental. 4. Masukkan tahu + sayur beku, masak 2 menit. 5. Masukkan mie, aduk 30 detik. Tuang ke mangkuk, tata telur, taburi daun bawang, chilli crisp, wijen, peras jeruk.
Variasi: PEDAS: +1 sdt sambal, 1/2 sdt bubuk cabai. CREAMY: 100 ml air ganti susu + 1 sdm selai kacang.
Tips: 1. Rebus mie terpisah lalu tiriskan, mie tidak lembek. 2. Kuah 350 ml saja, jangan banjiri mangkuk. 3. Sajikan langsung, mie menyerap kuah dalam 5 menit."""


def main():
    # Gate lokal: entry harus 1-1000 karakter (kit gate).
    assert 1 <= len(ENTRY) <= 1000, "entry di luar 1-1000 karakter"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
