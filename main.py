"""Cerita Pendek Terbaik untuk Animasi AI - make.fun bounty entry.

Writes the short story to /output/entry.txt (the grader sets
MAKEFUN_OUTPUT_DIR). Deterministic, standard library only.
"""

import os

TEXT = """Penyapu Bintang
Setiap pukul empat pagi, sebelum kota bangun, Pak Darma menyapu bintang-bintang yang jatuh semalam di trotoar. Bintang yang redup ia masukkan ke karung beras; yang masih berdenyut ia kembalikan ke langit dengan galah bambu.
Suatu pagi, bintang terkecil tidak mau naik. Ia bergetar di genangan air dan berbisik, "Di bawah sini ada anak yang takut gelap." Pak Darma menoleh. Di jendela lantai dua, seorang gadis kecil memeluk lutut, menatap trotoar yang gelap.
Pak Darma tidak menyapunya. Ia meletakkan bintang itu di pot kosong di bawah jendela gadis itu, lalu menyiramnya dengan air dari botol minumnya. Bintang itu mekar menjadi bunga bercahaya, dan cahaya lembutnya naik ke kaca jendela.
Sejak itu, setiap malam gadis itu tidur tanpa takut. Dan setiap pukul empat, Pak Darma menyiram bunga bintangnya dulu, baru menyapu langit yang jatuh."""


MIN_CHARS = 1
MAX_CHARS = 1000


def check_text(text):
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry length {len(text)} outside {MIN_CHARS}-{MAX_CHARS} chars"
        )
    # A complete story for animation needs its beats in order: the
    # sweeper at work, the star that refuses, the planting, the bloom.
    for beat in ("Pak Darma menyapu", "tidak mau naik", "pot kosong", "bunga bercahaya"):
        if beat not in text:
            raise ValueError(f"story is missing its beat: {beat}")
    # Title plus four scenes, one paragraph each: four line breaks.
    if text.count("\n") < 4:
        raise ValueError("story lost its scene breaks")


def main():
    check_text(TEXT)
    out_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output").strip() or "/output"
    os.makedirs(out_dir, exist_ok=True)
    final_path = os.path.join(out_dir, "entry.txt")
    tmp_path = os.path.join(out_dir, f".entry.txt.{os.getpid()}.tmp")
    try:
        with open(tmp_path, "w", encoding="utf-8") as fh:
            fh.write(TEXT)
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp_path, final_path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
