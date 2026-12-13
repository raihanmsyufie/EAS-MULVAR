"""Helper blok panduan web (dipakai konten.py)."""
# ---------- format ----------
def n(x, k=3):
    return ("−" if x < 0 else "") + f"{abs(x):.{k}f}".replace(".", ",")


def xn(x, k=3):
    return ("-" if x < 0 else "") + f"{abs(x):.{k}f}"


def sp(x, k=3):  # angka gaya output SPSS (titik, tanpa nol depan untuk |x|<1 pada sig)
    return f"{x:.{k}f}"


def sig(x):
    return ".000" if x < 0.0005 else f"{x:.3f}"[1:] if x < 1 else "1.000"


def mk(t): return f'<span class="mark">{t}</span>'


def L(s, **kw):
    for k, v in kw.items():
        s = s.replace("«" + k + "»", str(v))
    return s


def cell(v, f=None, k=None, **kw):
    c = {"v": v}
    if f: c["f"] = f
    if k: c["k"] = k
    c.update(kw)
    return c


def T(*b): return list(b)
def teks(h): return {"t": "teks", "html": h}
def kartu(j, h, kelas=""): return {"t": "kartu", "judul": j, "html": h, "kelas": kelas}
def catat(h): return kartu("Yang dicatat di lembar jawaban", h, "catat")
def jebak(*li): return kartu("Jebakan", "<ul>" + "".join(f"<li>{x}</li>" for x in li) + "</ul>", "jebak")
def ul(*li): return "<ul>" + "".join(f"<li>{x}</li>" for x in li) + "</ul>"


def tabel(head, rows, judul=None, sorot=None, kiri=None):
    b = {"t": "tabel", "head": head, "rows": rows}
    if judul: b["judul"] = judul
    if sorot: b["sorot"] = sorot
    if kiri: b["kiri"] = kiri
    return b


def rumus(tex, ket=None, judul=None):
    b = {"t": "rumus", "tex": tex}
    if ket: b["ket"] = ket
    if judul: b["judul"] = judul
    return b


def uji(baris, judul="Pengujian lengkap"): return {"t": "uji", "judul": judul, "baris": baris}
def latihan(*soal, judul=None): return {"t": "latihan", "soal": list(soal), **({"judul": judul} if judul else {})}
def q(soal, kunci, jw, tol=0.01, unit=""): return {"q": soal, "k": kunci, "tol": tol, "unit": unit, "jw": jw}
def kertas(h, judul=None): return {"t": "kertas", "html": h, **({"judul": judul} if judul else {})}
def kalk(langkah, judul=None, cat=None, model="fx-350ES PLUS"):
    b = {"t": "kalk", "model": model, "langkah": langkah}
    if judul: b["judul"] = judul
    if cat: b["cat"] = cat
    return b


def kk(keys, ket="", layar=None):
    d = {"k": keys, "ket": ket}
    if layar: d["layar"] = layar
    return d


def jalur(**tab): return {"t": "jalur", "tab": [{"nama": k.replace("_", " "), "blok": v} for k, v in tab.items()]}
def spss(judul, head, rows, lab=1, cat=None, baca=None):
    b = {"t": "spss", "judul": judul, "head": head, "rows": rows, "lab": lab}
    if cat: b["cat"] = cat
    if baca: b["baca"] = baca
    return b


def dialog(judul, path, baris, tombol=None):
    b = {"t": "dialog", "judul": judul, "path": path, "baris": baris}
    if tombol: b["tombol"] = tombol
    return b


def sheet(aktif, kol, baris, cat=None, tabs=None):
    return {"t": "sheet", "tabs": tabs or ["A", "B", "C Normal", "C Wilks"], "aktif": aktif, "kol": list(kol), "baris": baris, **({"cat": cat} if cat else {})}


STO = "Tombol variabel fx-350ES PLUS: A di (−), B di °'\", C di hyp, D di sin, X di ), Y di S⇔D. Simpan pakai SHIFT lalu RCL (STO), panggil pakai ALPHA."
