"""Bangun konten.js Panduan EAS Multivariat 2026 dari hasil.json. Angka tidak diketik tangan."""
import json
import math
from alat import *

H = json.load(open("hasil.json"))
U, E, S, C, N11, MN = H["U"], H["E"], H["S"], H["C"], H["n11"], H["minum"]
VAR = U["var"]
GR = ["Lancar", "Macet"]


def pct(x, k=1): return n(x * 100, k) + "%"
def sg(x): return "0,000" if x < 0.0005 else n(x, 3)
def s3(x): return n(x, 3)


def cek_teks(q, kunci, terima, jw=""):
    return {"q": q, "tipe": "teks", "kunci": kunci, "terima": terima, "jw": jw}


def cek_angka(q, k, jw, tol=0.01, unit=""):
    return {"q": q, "tipe": "angka", "k": k, "tol": tol, "jw": jw, "unit": unit}


def sim(judul, mulai, *soal): return {"t": "sim", "judul": judul, "mulai": mulai, "soal": list(soal)}


def teks_ul(*li): return teks(ul(*li))


def h2(t): return teks(f"<h2>{t}</h2>")


def tdk(h): return f'<span class="turun">{h}</span>'


# =====================================================================
# MULAI
# =====================================================================
peta = [{
    "id": "peta", "judul": "EAS Metode Multivariat 2026",
    "meta": "Analisis diskriminan dan analisis korespondensi, 30 soal isian, tertutup, kalkulator",
    "kenapa": f"""<p>Soal EAS berupa isian yang banyak, dikerjakan di kertas tanpa software. Artinya tiga kemampuan diuji sekaligus.
    Pertama {mk('paham konsep dasarnya')}, kedua {mk('membaca tabel output SPSS yang sudah tercetak')}, ketiga menghitung sedikit dengan kalkulator.
    Setiap uji hipotesis ditulis lengkap dengan H₀, H₁, tingkat signifikansi, statistik uji, daerah penolakan, keputusan, dan kesimpulan, dan semua angkanya diambil dari output.</p>
    <p>Halaman ini berdiri sendiri. Semua tabel dari dua studi kasus PPT kuliah (UMKM untuk diskriminan, e-commerce untuk korespondensi) sudah disalin ke sini,
    jadi tidak perlu membuka PPT. Soal ujian kemungkinan besar dibuat dengan PPT sebagai acuan sehingga angka dan konteksnya layak dikenali betul.</p>""",
    "blok": T(
        tabel(["Hal", "Isi"], [["Waktu", "Selasa, 15 Desember 2026, 07.30–09.30 WIB"], ["Sifat", "Tertutup, dikerjakan di kertas"],
                               ["Bekal", "Rumus A5 dan kalkulator. Tabel χ² dan F ada di langkah 9.3 untuk dicetak"],
                               ["Bentuk", "30 soal isian, konsep, membaca output, hitungan ringan"], ["Materi", "Analisis diskriminan (W14) dan analisis korespondensi (W15)"]], kiri=[1]),
        h2("Dua metode, dua pertanyaan berbeda"),
        tabel(["", "Analisis diskriminan", "Analisis korespondensi"], [
            ["Jenis teknik", "Dependensi (ada Y dan X)", "Interdependensi (tidak ada variabel dependen)"],
            ["Data", "Y kategorik, X metrik", "Dua variabel kategorik dalam tabel kontingensi"],
            ["Pertanyaan", "Variabel apa yang membedakan kelompok, dan objek baru masuk kelompok mana?", "Kategori mana yang sering muncul bersama?"],
            ["Uji kunci", "Wilks' Lambda, Box's M, F univariat", "χ² independensi"],
            ["Hasil akhir", "Fungsi diskriminan dan tabel ketepatan klasifikasi", "Peta (plot) korespondensi dan jarak antar titik"],
            ["Studi kasus PPT", "Kredit UMKM lancar atau macet, 90 debitur", "Usia pelanggan dan metode pembayaran, 640 pelanggan"]], kiri=[1, 2]),
        {"t": "alur", "item": [
            {"b": "1. Konsep diskriminan", "isi": "Cerita bank yang menyaring calon debitur.", "small": "Soal isian konsep"},
            {"b": "2. Output diskriminan", "isi": "Sembilan tabel SPSS kasus UMKM, uji lengkap.", "small": "Membaca output"},
            {"b": "3. Hitung diskriminan", "isi": "Λ, r_c, skor Z, cutting score, APER, Press's Q.", "small": "Kalkulator"},
            {"b": "4. Konsep korespondensi", "isi": "Cerita membuat peta dari tabel silang.", "small": "Soal isian konsep"},
            {"b": "5. Output korespondensi", "isi": "Tabel kontingensi sampai biplot kasus e-commerce.", "small": "Membaca output"},
            {"b": "6. Hitung korespondensi", "isi": "E, χ², profil, inersia, jarak Euclidean.", "small": "Kalkulator"},
            {"b": "7. Bedah EAS 2025", "isi": "Pola soal tahun lalu.", "small": "Soal asli"},
            {"b": "8. Simulasi 45 soal", "isi": "Tiga paket berisi 15 soal, dicek otomatis.", "small": "Data latihan"},
            {"b": "9. Penutup", "isi": "Jalur kilat, cheat sheet per kegunaan, tabel uji.", "small": "Bahan A5"},
        ]},
        kartu("Cara pakai halaman ini", ul(
            "Tabel bergaya output (judul tebal di atas, garis tipis) adalah tiruan output SPSS, angkanya sama persis dengan PPT. Nomor di bawahnya menjelaskan cara membacanya.",
            "Kartu bergaris kotak berisi kalimat yang siap ditulis di lembar jawaban.",
            "Kartu merah berisi jebakan yang sering membuat jawaban salah.",
            "Soal latihan dicek otomatis, angka boleh pakai koma atau titik.",
            "Lampiran matriks di akhir hanya untuk jaga-jaga dan bukan inti ujian.")),
    )}]



# =====================================================================
# BABAK 1 KONSEP DISKRIMINAN
# =====================================================================
b1 = []
b1.append({
    "id": "d-apa", "judul": "Apa itu analisis diskriminan", "meta": "Cerita pembuka tentang bank yang menyaring calon debitur",
    "kenapa": f"""<p>Bayangkan sebuah bank daerah. Dari arsipnya, bank sudah tahu debitur mana yang kreditnya lancar dan mana yang macet. Bank juga punya data omzet,
    lama usaha, rasio utang, dan jumlah tenaga kerja tiap debitur. Ada dua pertanyaan. Ciri apa yang paling membedakan debitur lancar dari yang macet?
    Lalu, kalau datang calon debitur baru, ia lebih mirip kelompok yang mana? Analisis diskriminan menjawab keduanya dengan {mk('satu skor gabungan Z')}
    yang dibuat dari variabel-variabel tadi.</p>""",
    "blok": T(
        rumus(r"Z = a_0 + a_1X_1 + a_2X_2 + \cdots + a_pX_p",
              [["Z", "skor diskriminan satu objek"], ["a_0", "konstanta"], ["a_j", "koefisien (bobot) variabel ke-j"], ["X_j", "variabel prediktor metrik"]],
              "Fungsi diskriminan, kombinasi linear prediktor"),
        tabel(["Unsur", "Isi"], [
            ["Jenis teknik", "Dependensi. Ada variabel respons dan prediktor"],
            ["Variabel responss Y", "Kategorik (nonmetrik, nominal), dua kelompok atau lebih"],
            ["Variabel prediktor X", "Metrik (interval atau rasio)"],
            ["Tujuan 1", "Menguji apakah profil antar kelompok berbeda signifikan"],
            ["Tujuan 2", "Mencari variabel pembeda yang paling berkontribusi"],
            ["Tujuan 3", "Mengklasifikasikan objek baru ke salah satu kelompok"],
            ["Banyak fungsi", "min(g − 1, p), g banyak kelompok dan p banyak prediktor. Dua kelompok selalu menghasilkan satu fungsi"]], kiri=[1]),
        tabel(["Bidang", "Contoh kelompok"], [["Perbankan", "Kredit UMKM lancar atau macet"], ["Manufaktur", "Produk lolos atau gagal uji mutu"],
                                              ["Rantai pasok", "Pemasok layak, bersyarat, tidak layak"], ["Pemasaran", "Pelanggan loyal atau churn"],
                                              ["Keuangan", "Prediksi kebangkrutan, misalnya Altman Z-score"]], judul="Contoh penerapan", kiri=[1]),
        catat("Analisis diskriminan adalah teknik dependensi untuk membedakan dua kelompok atau lebih berdasarkan sejumlah variabel prediktor metrik, dengan variabel respons kategorik. "
              "Hasilnya fungsi diskriminan berupa kombinasi linear prediktor yang dipakai untuk menguji perbedaan kelompok, menentukan variabel pembeda, dan mengklasifikasikan objek baru."),
        jebak("Y metrik dan X kategorik itu kebalikan dari diskriminan. Kalau Y metrik, itu regresi atau ANOVA.",
              "Tiga kelompok dengan empat prediktor menghasilkan min(2, 4) = 2 fungsi, bukan 3."),
        latihan(q("Ada 3 kelompok pemasok dan 5 prediktor. Berapa fungsi diskriminan maksimum?", 2, "min(g − 1, p) = min(2, 5) = 2."),
                q("Ada 4 segmen pelanggan dan 2 prediktor. Berapa fungsi maksimum?", 2, "min(3, 2) = 2. Kali ini p yang membatasi.")),
    )})

b1.append({
    "id": "d-fisher", "judul": "Ide Fisher, jauh antar kelompok dan rapat di dalam kelompok", "meta": "Cara koefisien a dipilih",
    "kenapa": f"""<p>Ada banyak cara menggabungkan omzet, lama usaha, dan rasio utang menjadi satu skor. Fisher (1936) memilih bobot a yang membuat
    {mk('rata-rata skor tiap kelompok sejauh mungkin, sekaligus variasi skor di dalam kelompok sekecil mungkin')}. Ibarat memotret dua kerumunan dari sudut yang
    membuat keduanya paling terpisah.</p>""",
    "blok": T(
        rumus(r"\max_{\mathbf a}\;\frac{\mathbf a^{T}\mathbf B\,\mathbf a}{\mathbf a^{T}\mathbf W\,\mathbf a}",
              [[r"\mathbf B", "matriks jumlah kuadrat dan hasil kali antar kelompok (between)"], [r"\mathbf W", "matriks jumlah kuadrat dan hasil kali dalam kelompok (within)"],
               [r"\mathbf a", "vektor koefisien fungsi diskriminan"]], "Kriteria Fisher"),
        teks("<p>Penyelesaiannya adalah vektor eigen dari matriks W⁻¹B, dan nilai eigennya (eigenvalue) menyatakan rasio antar per dalam kelompok tadi. "
             "Itulah mengapa tabel SPSS berjudul <b>Eigenvalues</b>. Eigenvalue besar berarti kelompok terpisah jelas.</p>"),
        tabel(["Jenis", "Ciri", "Status di kuliah"], [
            ["Linear (LDA, Fisher)", "Kovarians bersama Σ untuk semua kelompok, batas pemisah garis lurus", "Fokus kuliah dan ujian"],
            ["Kuadratik (QDA)", "Kovarians berbeda tiap kelompok, batas pemisah melengkung", "Cukup kenal namanya"],
            ["Terregularisasi (RDA)", "Campuran QDA dan LDA dengan parameter λ antara 0 dan 1", "Cukup kenal namanya"],
            ["Robust", "Rata-rata dan kovarians diduga dengan cara yang tahan <i>outlier</i>", "Cukup kenal namanya"]], judul="Macam analisis diskriminan", kiri=[1]),
        catat("Pendekatan Fisher memilih koefisien a yang memaksimumkan rasio keragaman antar kelompok terhadap keragaman dalam kelompok (aᵀBa / aᵀWa). "
              "Koefisien diperoleh dari vektor eigen W⁻¹B."),
        jebak("B adalah between (antar), W adalah within (dalam). Jangan tertukar saat menulis rasio.",
              "Eigenvalue bukan persen. Persen ada di kolom % of Variance."),
    )})

b1.append({
    "id": "d-asumsi", "judul": "Asumsi dan cara memeriksanya", "meta": "Enam syarat sebelum fungsi dipercaya",
    "kenapa": f"""<p>Fungsi diskriminan linear memakai satu matriks kovarians gabungan untuk semua kelompok. Itu hanya adil kalau {mk('variasi tiap kelompok mirip')}
    dan datanya berperilaku normal. Karena itu asumsi diperiksa dulu sebelum fungsi ditafsirkan.</p>""",
    "blok": T(
        tabel(["No", "Asumsi", "Arti", "Diperiksa lewat"], [
            ["1", "Normal multivariat", "Vektor X tiap kelompok berdistribusi normal multivariat", "Q-Q plot jarak Mahalanobis (dari materi ETS)"],
            ["2", "Homogenitas kovarians", "Σ₁ = Σ₂ = … = Σg", "Box's M, Sig. > α berarti homogen"],
            ["3", "Tidak ada multikolinearitas", "Antar prediktor tidak berkorelasi sangat tinggi", "Pooled within-groups correlation, tolerance > 0,10, VIF < 10"],
            ["4", "Tidak ada <i>outlier</i>", "<i>Outlier</i> menggeser rata-rata dan kovarians", "Jarak Mahalanobis"],
            ["5", "Hubungan linear", "Hubungan antar prediktor di dalam kelompok linear", "Scatter plot"],
            ["6", "Sampel memadai", "Kelompok terkecil > banyak prediktor, idealnya ≥ 20 objek per prediktor", "Lihat n tiap kelompok"]], kiri=[1, 2, 3]),
        catat("Asumsi analisis diskriminan linear meliputi data normal multivariat, matriks varians-kovarians antar kelompok homogen, tidak ada multikolinearitas, tidak ada outlier, hubungan linear, dan ukuran sampel memadai."),
        jebak("Untuk Box's M yang diharapkan justru H₀ gagal ditolak (Sig. besar). Sig. kecil berarti asumsi dilanggar.",
              "VIF dan tolerance adalah kebalikan. Tolerance 0,752 berarti VIF = 1/0,752 = 1,330."),
        latihan(q("Tolerance suatu prediktor 0,80. Berapa VIF-nya?", 1.25, "VIF = 1/tolerance = 1/0,80 = 1,25."), q("VIF 1,097. Berapa tolerance?", 0.912, "1/1,097 = 0,912.")),
    )})

b1.append({
    "id": "d-logistik", "judul": "Diskriminan lawan regresi logistik", "meta": "Pola soal EAS 2025 no 7 sampai 10",
    "kenapa": f"""<p>Keduanya sama-sama memprediksi kelompok dari beberapa prediktor, jadi soal sering meminta perbandingannya. Kuncinya {mk('logistik lebih longgar asumsinya')},
    diskriminan lebih efisien kalau asumsinya terpenuhi.</p>""",
    "blok": T(
        tabel(["Aspek", "Diskriminan linear", "Regresi logistik"], [
            ["Bentuk model", "Z = a₀ + a₁X₁ + … + aₚXₚ", "ln[π/(1 − π)] = β₀ + β₁X₁ + … + βₚXₚ"],
            ["Variabel respons", "Kategorik, dua kelompok atau lebih", "Kategorik, biner, multinomial, atau ordinal"],
            ["Variabel prediktor", "Metrik (interval atau rasio)", "Metrik maupun kategorik (dummy)"],
            ["Asumsi utama", "Normal multivariat dan kovarians homogen", "Tanpa asumsi normal dan homogen, observasi independen, linear dalam logit"],
            ["Metode estimasi", "Pendekatan Fisher (eigen W⁻¹B)", "Maximum likelihood (iteratif)"],
            ["Uji signifikansi", "Wilks' Lambda, χ² Bartlett, F univariat", "Uji G (likelihood ratio) dan uji Wald"],
            ["Kebaikan model", "Hit ratio, Press's Q, korelasi kanonik", "Hosmer–Lemeshow, R² Nagelkerke, hit ratio"],
            ["Interpretasi", "Koefisien standar dan structure matrix", "Odds ratio = exp(β)"],
            ["Hasil prediksi", "Skor Z dan kelompok prediksi", "Peluang π(x) dan kelompok prediksi"]], kiri=[1, 2], sorot=[1, 2, 3, 4]),
        tabel(["Pilih diskriminan jika", "Pilih regresi logistik jika"], [
            ["Asumsi normal multivariat dan homogenitas terpenuhi", "Asumsi normal atau homogenitas dilanggar"],
            ["Semua prediktor metrik", "Ada prediktor kategorik"],
            ["Sampel relatif kecil, LDA lebih efisien", "Yang dibutuhkan peluang dan odds ratio"],
            ["Ingin memetakan tiga kelompok atau lebih di ruang fungsi", "Sampel besar (sering disarankan ≥ 10 kejadian per prediktor)"]], kiri=[0, 1]),
        kartu("Contoh di kasus UMKM", "<p>Pada data UMKM yang sama, regresi logistik menghasilkan ketepatan klasifikasi 88,9% dan LDA 85,6%, jadi tidak jauh berbeda. "
              "Koefisien logistik rasio utang dibaca lewat odds, misalnya setiap kenaikan 1 poin rasio utang menurunkan odds lancar sekitar 12,3%.</p>"),
        catat("Perbedaan utamanya, diskriminan menuntut prediktor metrik serta asumsi normal multivariat dan kovarians homogen, diestimasi dengan pendekatan Fisher. "
              "Regresi logistik menerima prediktor metrik maupun kategorik, tanpa asumsi normalitas, diestimasi dengan maximum likelihood."),
    )})

b1.append({
    "id": "d-aturan", "judul": "Aturan klasifikasi objek baru", "meta": "Cutting score dan fungsi klasifikasi Fisher",
    "kenapa": f"""<p>Setelah fungsi jadi, calon debitur baru dihitung skor Z-nya. Lalu Z dibandingkan dengan sebuah {mk('titik potong (cutting score)')} di antara
    rata-rata skor dua kelompok, yang disebut centroid. Cara kedua memakai fungsi klasifikasi Fisher, satu fungsi per kelompok, lalu pilih yang nilainya terbesar.
    Untuk dua kelompok, keduanya memberi keputusan yang sama.</p>""",
    "blok": T(
        rumus(r"Z_{cut}=\frac{\bar Z_1+\bar Z_2}{2}", [[r"\bar Z_k", "centroid kelompok k (tabel Functions at Group Centroids)"]], "Ukuran atau prior kelompok sama"),
        rumus(r"Z_{cut}=\frac{n_1\bar Z_2+n_2\bar Z_1}{n_1+n_2}", [["n_k", "ukuran kelompok k"]], "Ukuran kelompok berbeda (dibobot)"),
        teks("<p>Aturannya, jika Z̄₁ > Z̄₂ maka objek masuk kelompok 1 bila Z > Z<sub>cut</sub>, dan kelompok 2 bila sebaliknya. Pada rumus berbobot, centroid kelompok "
             "dikalikan ukuran kelompok lain sehingga titik potong bergeser mendekati kelompok kecil dan kelompok besar mendapat wilayah lebih luas.</p>"),
        rumus(r"C_k(\mathbf x)=c_{k0}+c_{k1}X_1+\cdots+c_{kp}X_p", [["C_k", "nilai fungsi klasifikasi kelompok k (tabel Classification Function Coefficients)"],
                                                                     [r"c_{k0}", "konstanta, sudah memuat ln π_k (peluang prior)"]], "Fungsi klasifikasi Fisher"),
        teks("<p>Hitung C untuk tiap kelompok, objek masuk kelompok dengan C terbesar.</p>"),
        catat("Objek baru diklasifikasikan dengan membandingkan skor diskriminannya terhadap cutting score. Jika centroid kelompok 1 lebih besar, objek dengan Z > Z<sub>cut</sub> masuk kelompok 1."),
        jebak("Arah ditentukan oleh centroid, bukan oleh tanda Z. Kalau centroid kelompok 1 negatif, Z yang lebih kecil dari Z<sub>cut</sub> justru masuk kelompok 1.",
              "Di SPSS, Prior Probabilities = All groups equal artinya pakai rumus prior sama, walaupun ukuran kelompok berbeda."),
        latihan(q("Centroid kelompok A = 1,2 dan B = −0,8 dengan prior sama. Berapa Z<sub>cut</sub>?", 0.2, "(1,2 + (−0,8))/2 = 0,2."),
                q("Soal sama, tetapi n_A = 60 dan n_B = 40 (berbobot). Berapa Z<sub>cut</sub>?", -0.0, "(60(−0,8) + 40(1,2))/100 = (−48 + 48)/100 = 0.", tol=0.005)),
    )})

b1.append({
    "id": "d-ketepatan", "judul": "Ketepatan klasifikasi dan tingkat kesalahan", "meta": "Confusion matrix, APER, validasi silang, PPER, Press's Q, C_pro",
    "kenapa": f"""<p>Fungsi yang baik harus lebih pintar dari tebakan acak. Ukurannya dimulai dari {mk('tabel silang kelompok aktual lawan prediksi')} (confusion matrix).
    Diagonalnya adalah yang tepat, sisanya salah klasifikasi.</p>""",
    "blok": T(
        tabel(["Aktual \\ Prediksi", "Kelompok 1", "Kelompok 2", "Total"], [["Kelompok 1", "n₁₁ (benar)", "n₁₂ (salah)", "n₁"], ["Kelompok 2", "n₂₁ (salah)", "n₂₂ (benar)", "n₂"]]),
        rumus(r"\text{Akurasi (hit ratio)}=\frac{n_{11}+n_{22}}{N},\qquad \text{APER}=\frac{n_{12}+n_{21}}{N}=1-\text{akurasi}", None, "Apparent error rate"),
        tabel(["Cara menduga kesalahan", "Ide"], [
            ["Original (resubstitusi)", "Fungsi diuji pada data yang sama dengan pembentuknya, cenderung terlalu optimis"],
            ["Validasi silang (leave-one-out)", "Dari n objek, n − 1 dipakai membentuk fungsi dan 1 sisanya diuji. Diulang n kali, proporsi salahnya adalah dugaan tingkat kesalahan"],
            ["PPER sederhana", "Posterior probability error rate. Dipakai bila proporsi sampel mendekati prior target, setiap objek berbobot sama"],
            ["PPER berstrata", "Dipakai bila proporsi sampel berbeda dari prior. Bobot objek kelompok j = π_j/n_j, label asal harus diketahui"]], kiri=[1]),
        rumus(r"\text{Press's }Q=\frac{[N-(n_c\,K)]^{2}}{N(K-1)}", [["N", "total objek"], ["n_c", "banyak objek yang tepat diklasifikasi"], ["K", "banyak kelompok"]], "Press's Q, dibanding χ²(α; 1)"),
        rumus(r"C_{pro}=p_1^2+p_2^2+\cdots,\qquad C_{max}=\frac{n_{\text{terbesar}}}{N}", [["p_k", "proporsi ukuran kelompok k"]], "Pembanding tebakan acak"),
        tabel(["Kriteria model baik", "Batas"], [["Hit ratio", "> 1,25 × C_pro (Hair dkk.)"], ["Press's Q", "> χ²(α; 1), yaitu 3,841 (α = 5%) atau 6,635 (α = 1%)"],
                                                 ["Cross-validated", "Tidak jauh di bawah original"]], kiri=[1]),
        jebak("APER dihitung dari sel di luar diagonal, bukan dari kolom Total.", "Press's Q memakai χ² dengan df = 1, apa pun banyak kelompoknya.",
              "C_pro memakai proporsi kuadrat, bukan proporsi biasa."),
        latihan(q("Dari 80 objek dua kelompok, 64 tepat. Berapa APER (%)?", 20, "APER = 16/80 = 0,20 = 20%.", 0.1, "%"),
                q("Dari soal yang sama, berapa Press's Q?", 28.8, "[80 − 64(2)]²/(80 × 1) = (−48)²/80 = 28,8.", 0.05)),
    )})

b1.append({
    "id": "d-seleksi", "judul": "Seleksi variabel forward, backward, stepwise", "meta": "Kalau tidak semua prediktor dimasukkan sekaligus",
    "kenapa": f"""<p>Di kasus UMKM, keempat prediktor dimasukkan bersama (Enter independents together). Cara lain adalah memilih prediktor bertahap, ibarat
    {mk('merekrut pemain satu per satu')} menurut kriteria tertentu.</p>""",
    "blok": T(
        tabel(["Prosedur", "Mulai dari", "Tiap tahap", "Berhenti ketika"], [
            ["Forward selection", "Model kosong", "Masukkan satu variabel paling penting, misalnya Sig. di bawah batas atau korelasi parsial terbesar di atas batas", "Tidak ada lagi variabel yang memenuhi kriteria masuk"],
            ["Backward selection", "Model penuh (semua variabel)", "Keluarkan satu variabel paling tidak penting dengan kriteria yang sama", "Tidak ada lagi variabel yang dikeluarkan"],
            ["Stepwise selection", "Model kosong", "Gabungan keduanya, dalam satu tahap bisa ada yang masuk dan ada yang keluar", "Kriteria masuk dan keluar tidak terpenuhi lagi"]], kiri=[1, 2, 3]),
        jebak("Stepwise berbeda dari forward karena variabel yang sudah masuk boleh dikeluarkan lagi."),
    )})

# =====================================================================
# BABAK 2 OUTPUT UMKM
# =====================================================================
b2 = []
nU = U["n"]
b2.append({
    "id": "u-kasus", "judul": "Studi kasus kredit UMKM industri pengolahan", "meta": "Data dan langkah SPSS",
    "kenapa": f"""<p>Sebuah bank daerah ingin tahu karakteristik yang membedakan debitur UMKM industri pengolahan (makanan, konveksi, kerajinan) yang kreditnya lancar dan macet,
    sekaligus membuat aturan menilai calon debitur baru. Data diambil dari {mk(f'{U["N"]} debitur, {nU[0]} lancar dan {nU[1]} macet')}.</p>""",
    "blok": T(
        tabel(["Variabel", "Keterangan", "Skala"], [["Y Status", "Status kredit, 1 = Lancar, 2 = Macet", "Nominal"], ["X₁ Omzet", "Omzet rata-rata per bulan", "Juta rupiah"],
                                                     ["X₂ Lama usaha", "Lama usaha berjalan", "Tahun"], ["X₃ Rasio utang", "Rasio utang terhadap modal (DER)", "Persen"],
                                                     ["X₄ Tenaga kerja", "Jumlah tenaga kerja", "Orang"]], kiri=[1]),
        dialog("Discriminant Analysis", "Analyze ▸ Classify ▸ Discriminant", [
            {"l": "Grouping Variable", "v": "Status(1 2)", "a": "Isi rentang kode kelompok lewat Define Range, minimum 1 maksimum 2."},
            {"l": "Independents", "v": "X1 X2 X3 X4"},
            {"l": "Metode", "radio": ["Enter independents together", "Use stepwise method"], "v": "Enter independents together", "a": "Semua prediktor masuk sekaligus, tanpa seleksi."},
            {"seksi": "Statistics"},
            {"cek": True, "l": "Means, Univariate ANOVAs, Box's M", "a": "Menghasilkan Group Statistics, Tests of Equality of Group Means, dan Box's M."},
            {"cek": True, "l": "Fisher's, Unstandardized, Within-groups correlation", "a": "Fisher's memberi fungsi klasifikasi, Unstandardized memberi koefisien fungsi Z."},
            {"seksi": "Classify"},
            {"radio": ["All groups equal", "Compute from group sizes"], "v": "All groups equal", "l": "Prior", "a": "Prior sama sehingga cutting score memakai rata-rata dua centroid."},
            {"cek": True, "l": "Summary table, Leave-one-out classification", "a": "Menghasilkan tabel ketepatan original dan cross-validated."},
            {"seksi": "Save"}, {"cek": True, "l": "Discriminant scores"}]),
        teks("<p>Urutan membaca output di langkah berikutnya mengikuti urutan logis analisis, yaitu beda rata-rata, asumsi, signifikansi fungsi, kontribusi variabel, fungsi dan klasifikasi, lalu ketepatan.</p>"),
    )})

gs = []
for k, nm in enumerate(GR + ["Total"]):
    for j in range(4):
        gs.append([{"v": nm, "r": 4} if j == 0 else None, VAR[j], s3(U["mean"][k][j]), s3(U["sd"][k][j])])
eq_rows = [[VAR[j], {"v": s3(U["eq"][j][0]), "hl": j == 2}, n(U["eq"][j][1], 3), "1", "88", {"v": sg(U["eq_sig"][j]), "hl": j == 3}] for j in range(4)]
b2.append({
    "id": "u-mean", "judul": "Group Statistics dan Tests of Equality of Group Means", "meta": "Variabel mana yang berbeda antar kelompok, satu per satu",
    "kenapa": f"""<p>Langkah pertama melihat rata-rata tiap kelompok, lalu menguji tiap variabel secara terpisah (univariat). Ini mirip ANOVA satu arah per variabel.
    {mk('Wilks Λ kecil dan F besar')} berarti variabel itu membedakan kelompok.</p>""",
    "blok": T(
        spss("Group Statistics", [["Status", "Variabel", "Mean", "Std. Deviation"]], gs, lab=2),
        spss("Tests of Equality of Group Means", [["Variabel", "Wilks' Lambda", "F", "df1", "df2", "Sig."]], eq_rows, baca=[
            "Debitur lancar rata-rata beromzet lebih tinggi (83,360 lawan 63,615 juta), usahanya lebih lama (9,260 lawan 5,825 tahun), dan rasio utangnya lebih rendah (45,036% lawan 64,950%).",
            "df1 = g − 1 = 1 dan df2 = N − g = 90 − 2 = 88.",
            "X₃ punya Λ terkecil (0,553) dan F terbesar (71,070), jadi pembeda univariat terkuat.",
            "X₄ Sig. = 0,294 > 0,05, tenaga kerja tidak membedakan kelompok."]),
        rumus(r"\Lambda_j=\frac{SS_{W,j}}{SS_{T,j}}=\frac{1}{1+F\,\frac{g-1}{N-g}}", [[r"\Lambda_j", "Wilks univariat variabel j"], ["F", "statistik F di tabel yang sama"]],
              "Hubungan Λ dan F (bisa dipakai mengecek)"),
        uji([["Hipotesis", f"H₀: μ<sub>Lancar,3</sub> = μ<sub>Macet,3</sub> (rata-rata rasio utang debitur lancar dan macet sama)<br>H₁: μ<sub>Lancar,3</sub> ≠ μ<sub>Macet,3</sub>"],
             ["Tingkat signifikansi", "α = 0,05"],
             ["Statistik uji", f"F = 71,070 (Wilks Λ = 0,553), Sig. = 0,000"],
             ["Daerah penolakan", f"H₀ ditolak jika F > F(0,05; 1; 88) = {n(U['F_tab'], 3)} atau Sig. < 0,05"],
             ["Keputusan", "71,070 > 3,949 dan 0,000 < 0,05, H₀ ditolak"],
             ["Kesimpulan", "Rata-rata rasio utang debitur lancar dan macet berbeda signifikan sehingga rasio utang membedakan status kredit"]], "Pengujian lengkap X₃ rasio utang"),
        uji([["Hipotesis", "H₀: μ<sub>Lancar,4</sub> = μ<sub>Macet,4</sub><br>H₁: μ<sub>Lancar,4</sub> ≠ μ<sub>Macet,4</sub>"], ["Tingkat signifikansi", "α = 0,05"],
             ["Statistik uji", "F = 1,114, Sig. = 0,294"], ["Daerah penolakan", "H₀ ditolak jika F > 3,949 atau Sig. < 0,05"],
             ["Keputusan", "1,114 < 3,949 dan 0,294 > 0,05, H₀ gagal ditolak"],
             ["Kesimpulan", "Rata-rata jumlah tenaga kerja debitur lancar dan macet tidak berbeda signifikan"]], "Pengujian lengkap X₄ tenaga kerja"),
        catat("X₁, X₂, X₃ berbeda signifikan antar kelompok (Sig. 0,000 < 0,05), dengan X₃ rasio utang sebagai pembeda univariat terkuat (Λ terkecil 0,553). X₄ tidak berbeda signifikan (Sig. 0,294)."),
        jebak("Variabel terkuat dipilih dari Λ terkecil atau F terbesar, bukan Λ terbesar.", "Uji ini univariat. Variabel yang tidak signifikan di sini tetap boleh ada di fungsi."),
        latihan(q("Dengan F = 35,206, df1 = 1, df2 = 88, berapa Λ X₂?", 0.714, "1/(1 + 35,206/88) = 1/1,400 = 0,714.", 0.002)),
    )})

b2.append({
    "id": "u-box", "judul": "Log Determinants dan Box's M", "meta": "Asumsi kovarians homogen",
    "kenapa": f"""<p>Fungsi linear memakai satu kovarians gabungan. Itu hanya sah kalau {mk('matriks kovarians tiap kelompok sama')}. Log determinant adalah ringkasan ukuran
    variasi tiap matriks, kalau angkanya mirip berarti variasinya mirip. Box's M mengujinya secara formal.</p>""",
    "blok": T(
        spss("Log Determinants", [["Status", "Rank", "Log Determinant"]], [["Lancar", "4", "15,067"], ["Macet", "4", "14,693"], ["Pooled within-groups", "4", "14,968"]]),
        spss("Test Results", [["", "", "Nilai"]], [[{"v": "Box's M", "c": 2}, "5,840"], [{"v": "F", "r": 4}, "Approx.", "0,555"], ["df1", "10"], ["df2", "33076,737"], ["Sig.", {"v": "0,852", "hl": True}]],
             lab=2, cat="Tests null hypothesis of equal population covariance matrices.", baca=[
                 "Rank 4 karena ada 4 prediktor. Log determinant 14,69 sampai 15,07 hampir sama.",
                 "df1 = (g − 1)p(p + 1)/2 = 1 × 4 × 5/2 = 10.",
                 "Sig. 0,852 jauh di atas 0,05, jadi H₀ (homogen) tidak ditolak. Ini hasil yang diharapkan."]),
        uji([["Hipotesis", "H₀: Σ<sub>Lancar</sub> = Σ<sub>Macet</sub> (matriks varians-kovarians kedua kelompok homogen)<br>H₁: Σ<sub>Lancar</sub> ≠ Σ<sub>Macet</sub>"],
             ["Tingkat signifikansi", "α = 0,05"], ["Statistik uji", "Box's M = 5,840, F approx = 0,555, Sig. = 0,852"],
             ["Daerah penolakan", f"H₀ ditolak jika F > F(0,05; 10; 33076,737) ≈ {n(U['box_Ftab'], 3)} atau Sig. < 0,05"],
             ["Keputusan", "0,555 < 1,831 dan 0,852 > 0,05, H₀ gagal ditolak"],
             ["Kesimpulan", "Matriks varians-kovarians debitur lancar dan macet homogen sehingga fungsi diskriminan linear layak dipakai"]]),
        jebak("df2 Box's M sangat besar, nilai F tabelnya mendekati F(0,05; 10; ∞) = 1,831. Lebih aman memutuskan dari Sig.",
              "Box's M sensitif terhadap ketidaknormalan dan sampel besar. Kalau ditanya alasannya, sebutkan itu."),
    )})

kor = U["kor"]
kr = [[VAR[i]] + [({"v": s3(kor[i][j]), "hl": (i, j) == (3, 0)} if j <= i else "") for j in range(4)] for i in range(4)]
b2.append({
    "id": "u-multikol", "judul": "Multikolinearitas", "meta": "Pooled within-groups correlation, tolerance, VIF",
    "kenapa": f"""<p>Kalau dua prediktor hampir kembar, koefisiennya saling berebut peran dan tafsirannya jadi tidak stabil. Pemeriksaannya lewat
    {mk('korelasi di dalam kelompok')} dan tolerance atau VIF.</p>""",
    "blok": T(
        spss("Pooled Within-Groups Matrices (Correlation)", [["", "X₁", "X₂", "X₃", "X₄"]], kr),
        spss("Tolerance", [["Variabel", "Tolerance", "VIF"]], [[VAR[j], s3(U["tol"][j]), s3(U["vif"][j])] for j in range(4)], baca=[
            "Korelasi terbesar X₁ dengan X₄ (r = 0,444), jauh di bawah 0,80.",
            "Semua tolerance > 0,10 (terkecil 0,752) dan VIF < 10 (terbesar 1,330)."]),
        catat("Tidak terdapat multikolinearitas karena korelasi antar prediktor terbesar hanya 0,444 (< 0,80), semua tolerance > 0,10, dan semua VIF < 10. Koefisien fungsi stabil untuk ditafsirkan."),
    )})

b2.append({
    "id": "u-wilks", "judul": "Eigenvalues dan Wilks' Lambda", "meta": "Apakah fungsi diskriminan signifikan",
    "kenapa": f"""<p>Uji di langkah 2.2 melihat variabel satu per satu. Sekarang yang diuji adalah {mk('fungsi gabungannya')}. Eigenvalue mengukur kekuatan pemisahan,
    korelasi kanonik mengukur keeratan skor Z dengan keanggotaan kelompok, dan Wilks' Lambda mengujinya.</p>""",
    "blok": T(
        spss("Eigenvalues", [["Function", "Eigenvalue", "% of Variance", "Cumulative %", "Canonical Correlation"]], [["1", "1,482ᵃ", "100,0", "100,0", {"v": "0,773", "hl": True}]],
             cat="a. First 1 canonical discriminant functions were used in the analysis."),
        spss("Wilks' Lambda", [["Test of Function(s)", "Wilks' Lambda", "Chi-square", "df", "Sig."]], [["1", "0,403", "78,164", "4", {"v": "0,000", "hl": True}]], baca=[
            "Dua kelompok menghasilkan satu fungsi, jadi % of Variance 100.",
            "r_c = 0,773 sehingga r_c² = 0,597. Sebanyak 59,7% variasi skor diskriminan dijelaskan oleh perbedaan status kredit.",
            "Λ = 0,403 mendekati 0, pemisahan baik. Kalau mendekati 1 berarti kelompok tidak berbeda.",
            "df = p(g − 1) = 4 × 1 = 4."]),
        rumus(r"\Lambda=\frac{1}{1+\lambda}=\frac{1}{1+1{,}482}=0{,}403,\qquad r_c=\sqrt{\frac{\lambda}{1+\lambda}}=\sqrt{\frac{1{,}482}{2{,}482}}=0{,}773", None, "Dari eigenvalue"),
        rumus(r"\chi^2=-\left[N-1-\frac{p+g}{2}\right]\ln\Lambda=-\left[90-1-\frac{4+2}{2}\right]\ln(0{,}403)=78{,}16", [["N", "total objek"], ["p", "banyak prediktor"], ["g", "banyak kelompok"]], "χ² Bartlett"),
        uji([["Hipotesis", "H₀: vektor rata-rata kelompok lancar dan macet sama (fungsi diskriminan tidak signifikan)<br>H₁: vektor rata-rata kedua kelompok berbeda (fungsi signifikan)"],
             ["Tingkat signifikansi", "α = 0,05"], ["Statistik uji", "Wilks' Λ = 0,403, χ² = 78,164, df = 4, Sig. = 0,000"],
             ["Daerah penolakan", f"H₀ ditolak jika χ² > χ²(0,05; 4) = {n(U['chi_tab'], 3)} atau Sig. < 0,05"],
             ["Keputusan", "78,164 > 9,488 dan 0,000 < 0,05, H₀ ditolak"],
             ["Kesimpulan", "Fungsi diskriminan signifikan membedakan debitur lancar dan macet, dengan korelasi kanonik 0,773"]]),
        jebak("Eigenvalue 1,482 bukan persen dan bukan korelasi.", "Korelasi kanonik dikuadratkan dulu sebelum dibaca sebagai persen variasi.",
              "Λ kecil itu bagus, kebalikan dari intuisi \"angka besar berarti kuat\"."),
        latihan(q("Eigenvalue 0,850. Berapa Wilks Λ?", 0.541, "1/1,850 = 0,541.", 0.002), q("Eigenvalue 0,850. Berapa korelasi kanonik?", 0.678, "√(0,850/1,850) = √0,4595 = 0,678.", 0.002)),
    )})

b2.append({
    "id": "u-struktur", "judul": "Koefisien terstandardisasi dan structure matrix", "meta": "Variabel mana pembeda terkuat dan ke arah mana",
    "kenapa": f"""<p>Koefisien mentah tidak bisa dibandingkan karena satuannya berbeda (juta rupiah, tahun, persen, orang). Ada dua ukuran tanpa satuan.
    Koefisien terstandardisasi adalah bobot setelah semua variabel distandardkan, sedangkan {mk('structure matrix adalah korelasi tiap variabel dengan skor Z (di PPT disebut loading)')}.
    Untuk tafsiran, korelasi struktur lebih stabil, dan |r| ≥ 0,30 umumnya dianggap berarti.</p>""",
    "blok": T(
        spss("Standardized Canonical Discriminant Function Coefficients", [["Variabel", "Function 1"]], [[VAR[j], {"v": s3(U["std"][j]), "hl": j == 2}] for j in range(4)]),
        spss("Structure Matrix", [["Variabel", "Function 1"]], [[v, {"v": s3(x), "hl": i == 0}] for i, (v, x) in enumerate(U["struct"])],
             cat="Pooled within-groups correlations between discriminating variables and standardized canonical discriminant functions. Variables ordered by absolute size of correlation within function.",
             baca=["Centroid Lancar positif dan Macet negatif (langkah 2.7). Jadi tanda positif mendorong ke arah lancar, tanda negatif ke arah macet.",
                   "X₃ rasio utang terkuat (korelasi struktur −0,738, koefisien −0,742). Makin tinggi rasio utang, debitur makin mengarah ke macet.",
                   "X₂ lama usaha (0,520) dan X₁ omzet (0,460) berarah lancar.",
                   "X₄ tenaga kerja korelasi struktur 0,092 < 0,30, kontribusinya lemah."]),
        catat("Variabel pembeda terkuat adalah rasio utang (korelasi struktur −0,738), disusul lama usaha (0,520) dan omzet (0,460). Tenaga kerja tidak berarti (0,092 < 0,30). "
              "Rasio utang yang tinggi mengarah ke kredit macet, sedangkan usaha yang lama dan omzet tinggi mengarah ke kredit lancar."),
        jebak("Urutan di structure matrix sudah diurutkan menurut nilai mutlak. Baris pertama adalah yang terkuat.",
              "Arah dibaca bersama tanda centroid. Tanda negatif tidak otomatis berarti buruk."),
    )})

cf = U["cf"]
b2.append({
    "id": "u-fungsi", "judul": "Fungsi diskriminan, centroid, dan klasifikasi debitur baru", "meta": "Skor Z, cutting score, dan fungsi klasifikasi Fisher",
    "kenapa": f"""<p>Inilah bagian yang paling sering jadi soal hitung. Koefisien tak terstandardisasi membentuk fungsi Z, centroid menunjukkan posisi rata-rata tiap kelompok,
    lalu calon debitur dihitung skornya dan {mk('dibandingkan dengan cutting score')}.</p>""",
    "blok": T(
        spss("Canonical Discriminant Function Coefficients", [["Variabel", "Function 1"]], [[VAR[j], s3(U["unstd"][j])] for j in range(4)] + [["(Constant)", s3(U["const"])]],
             cat="Unstandardized coefficients"),
        spss("Functions at Group Centroids", [["Status", "Function 1"]], [["Lancar", s3(U["cent"][0])], ["Macet", s3(U["cent"][1])]],
             cat="Unstandardized canonical discriminant functions evaluated at group means. Centroid tidak tercetak di PPT dan dihitung dari eigenvalue, hasilnya sama dengan substitusi rata-rata kelompok ke fungsi Z."),
        rumus(r"Z = 0{,}799 + 0{,}025X_1 + 0{,}188X_2 - 0{,}067X_3 - 0{,}045X_4", None, "Fungsi diskriminan"),
        rumus(L(r"Z_{cut}=\frac{«a»+(«b»)}{2}=«c»", a=n(U["cent"][0], 3).replace(",", "{,}"), b=n(U["cent"][1], 3).replace(",", "{,}").replace("−", "-"),
                c=n(U["zcut_sama"], 3).replace(",", "{,}").replace("−", "-")), None, "Cutting score, prior sama (seperti di PPT)"),
        tabel(["Calon", "X₁", "X₂", "X₃", "X₄"], [["UMKM A", "78", "10", "48", "10"], ["UMKM B", "60", "5", "68", "12"]], judul="Calon debitur baru"),
        rumus(r"\begin{aligned}Z_A&=0{,}799+0{,}025(78)+0{,}188(10)-0{,}067(48)-0{,}045(10)=0{,}963\\Z_B&=0{,}799+0{,}025(60)+0{,}188(5)-0{,}067(68)-0{,}045(12)=-1{,}857\end{aligned}", None, "Skor calon"),
        teks(f"<p>Centroid Lancar lebih besar, jadi Z > −0,135 masuk Lancar. Z<sub>A</sub> = 0,963 > −0,135 sehingga {mk('UMKM A lancar')}. Z<sub>B</sub> = −1,857 < −0,135 sehingga UMKM B berisiko macet.</p>"),
        spss("Classification Function Coefficients", [["Variabel", "Lancar", "Macet"]], [[VAR[j], s3(cf[j][0]), s3(cf[j][1])] for j in range(4)] + [["(Constant)", s3(cf[4][0]), s3(cf[4][1])]],
             cat="Fisher's linear discriminant functions"),
        tabel(["Calon", "C<sub>Lancar</sub>", "C<sub>Macet</sub>", "Terbesar"], [["UMKM A", s3(U["CA"][0]), s3(U["CA"][1]), "Lancar"], ["UMKM B", s3(U["CB"][0]), s3(U["CB"][1]), "Macet"]],
              judul="Cara kedua, fungsi klasifikasi"),
        rumus(r"C_{Lancar}(A)=-22{,}698+0{,}236(78)+0{,}878(10)+0{,}353(48)+0{,}022(10)=21{,}654", None),
        kartu("Kalau ukuran kelompok dipakai (berbobot)", f"<p>Z<sub>cut</sub> = (n₁Z̄₂ + n₂Z̄₁)/N = (50({n(U['cent'][1],3)}) + 40({n(U['cent'][0],3)}))/90 = {n(U['zcut_beda'],3)}. "
              "Titik potong bergeser ke arah Macet (kelompok lebih kecil). Kedua calon tetap masuk kelompok yang sama.</p>"),
        kalk([kk([["0.799+0.025A+0.188B−0.067C−0.045D"]], "Ketik fungsi dengan ALPHA, A sampai D mewakili X₁ sampai X₄."),
              kk(["CALC"], "Kalkulator menanyakan A, B, C, D satu per satu."), kk([["78"], "=", ["10"], "=", ["48"], "=", ["10"], "="], "Isi data UMKM A.", "0.963"),
              kk(["CALC", ["60"], "=", ["5"], "=", ["68"], "=", ["12"], "="], "Tekan CALC lagi untuk UMKM B tanpa mengetik ulang fungsi.", "−1.857")], "Skor Z dengan CALC"),
        catat("Z<sub>A</sub> = 0,963 > Z<sub>cut</sub> = −0,135 dan C<sub>Lancar</sub> = 21,654 > C<sub>Macet</sub> = 18,971 sehingga UMKM A diklasifikasikan lancar. "
              "Z<sub>B</sub> = −1,857 < −0,135 dan C<sub>Macet</sub> = 24,228 terbesar sehingga UMKM B diklasifikasikan macet."),
        jebak("Pakai koefisien tak terstandardisasi (Canonical Discriminant Function Coefficients) untuk menghitung Z, bukan koefisien standar.",
              "Jangan lupa konstanta 0,799."),
        latihan(q("Calon C punya X₁ = 70, X₂ = 8, X₃ = 55, X₄ = 11. Berapa Z?", 0.799 + 0.025 * 70 + 0.188 * 8 - 0.067 * 55 - 0.045 * 11,
                  "0,799 + 1,750 + 1,504 − 3,685 − 0,495 = −0,127. Karena −0,127 > −0,135, tipis sekali masuk Lancar.", 0.003)),
    )})

kl = U["klas"]
b2.append({
    "id": "u-klas", "judul": "Classification Results, Press's Q, dan C_pro", "meta": "Seberapa tepat fungsi mengklasifikasikan",
    "kenapa": f"""<p>Tabel terakhir menghitung berapa debitur yang ditebak benar. Original memakai data pembentuk fungsi, {mk('cross-validated memakai leave-one-out')} sehingga lebih mendekati kinerja pada data baru.</p>""",
    "blok": T(
        spss("Classification Resultsᵃ,ᶜ", [[{"v": "", "c": 3}, {"v": "Predicted Group Membership", "c": 2}, "Total"], [{"v": "", "c": 3}, "Lancar", "Macet", ""]], [
            [{"v": "Original", "r": 4}, {"v": "Count", "r": 2}, "Lancar", {"v": "43", "hl": True}, "7", "50"], ["Macet", "6", {"v": "34", "hl": True}, "40"],
            [{"v": "%", "r": 2}, "Lancar", "86,0", "14,0", "100,0"], ["Macet", "15,0", "85,0", "100,0"],
            [{"v": "Cross-validatedᵇ", "r": 4}, {"v": "Count", "r": 2}, "Lancar", "43", "7", "50"], ["Macet", "6", "34", "40"],
            [{"v": "%", "r": 2}, "Lancar", "86,0", "14,0", "100,0"], ["Macet", "15,0", "85,0", "100,0"]], lab=3,
             cat="a. 85,6% of original grouped cases correctly classified. b. In cross validation, each case is classified by the functions derived from all cases other than that case. c. 85,6% of cross-validated grouped cases correctly classified.",
             baca=["Tepat = 43 + 34 = 77 dari 90, akurasi 85,6%, APER 13/90 = 14,4%.", "86,0% debitur lancar dan 85,0% debitur macet tertebak benar.",
                   "Cross-validated tetap 85,6%, model stabil untuk debitur baru.", "6 debitur macet lolos sebagai lancar. Bagi bank, kesalahan jenis ini lebih mahal."]),
        rumus(r"\begin{aligned}\text{Akurasi}&=\frac{43+34}{90}=0{,}856\\ Q&=\frac{[90-(77)(2)]^2}{90(2-1)}=\frac{(-64)^2}{90}=45{,}51\\ C_{pro}&=0{,}556^2+0{,}444^2=0{,}506,\quad 1{,}25\,C_{pro}=0{,}633\end{aligned}", None),
        uji([["Hipotesis", "H₀: ketepatan klasifikasi fungsi tidak lebih baik dari tebakan acak<br>H₁: ketepatan klasifikasi fungsi lebih baik dari tebakan acak"],
             ["Tingkat signifikansi", "α = 0,01 (seperti PPT), boleh juga 0,05"], ["Statistik uji", "Press's Q = 45,51"],
             ["Daerah penolakan", f"H₀ ditolak jika Q > χ²(0,01; 1) = {n(U['q_tab1'], 3)} (atau χ²(0,05; 1) = {n(U['q_tab5'], 3)})"],
             ["Keputusan", "45,51 > 6,635, H₀ ditolak"], ["Kesimpulan", "Fungsi diskriminan mengklasifikasikan debitur jauh lebih baik dari tebakan acak"]], "Pengujian Press's Q"),
        catat("Ketepatan klasifikasi 85,6% (77 dari 90 debitur), APER 14,4%. Hit ratio 0,856 > 1,25 C<sub>pro</sub> = 0,633 dan Press's Q = 45,51 > 6,635 sehingga model lebih baik dari tebakan acak. Hasil cross-validated sama (85,6%), model stabil."),
        jebak("Persen di baris % adalah per baris (per kelompok aktual), bukan per total.", "Akurasi total bukan rata-rata 86,0% dan 85,0%, melainkan 77/90."),
    )})

b2.append({
    "id": "u-simpul", "judul": "Kesimpulan kasus UMKM", "meta": "Empat kalimat yang merangkum seluruh output",
    "kenapa": "<p>Soal uraian sering ditutup dengan \"simpulkan hasil analisis\". Susunannya selalu empat bagian, mengikuti urutan output.</p>",
    "blok": T(
        tabel(["Bagian", "Isi"], [["Asumsi", "Matriks kovarians homogen (Box's M Sig. 0,852) dan tidak ada multikolinearitas"],
                                  ["Signifikansi", "Fungsi diskriminan signifikan (Wilks Λ 0,403, χ² 78,164, Sig. 0,000), korelasi kanonik 0,773"],
                                  ["Variabel pembeda", "Rasio utang paling dominan (arah macet), disusul lama usaha dan omzet (arah lancar). Tenaga kerja tidak berarti"],
                                  ["Kebaikan model", "Ketepatan 85,6% original dan cross-validated, di atas kriteria C_pro dan Press's Q"]], kiri=[1]),
        kartu("Rantai output", ul("Equality of means memberi gambaran variabel pembeda secara univariat.", "Box's M memberi izin memakai fungsi linear.",
                                  "Wilks memastikan fungsi bermakna.", "Structure matrix memberi arti fungsi.", "Fungsi Z dan centroid memberi aturan klasifikasi.",
                                  "Classification results mengukur seberapa bisa dipercaya aturan itu.")),
    )})

# =====================================================================
# BABAK 3 HITUNG DISKRIMINAN
# =====================================================================
b3 = []
b3.append({
    "id": "h-eigen", "judul": "Dari eigenvalue ke Λ, r_c, dan χ²", "meta": "Tiga rumus yang saling terhubung",
    "kenapa": f"<p>Soal hitung paling ringan adalah melengkapi tabel Eigenvalues dan Wilks yang sengaja dikosongkan. {mk('Cukup satu angka eigenvalue')} untuk mendapat semuanya.</p>",
    "blok": T(
        tabel(["Dicari", "Rumus", "UMKM"], [["Wilks Λ", "1/(1 + λ)", "1/2,482 = 0,403"], ["Korelasi kanonik", "√(λ/(1 + λ))", "√0,597 = 0,773"],
                                            ["r_c²", "λ/(1 + λ) = 1 − Λ", "0,597"], ["χ² Bartlett", "−(N − 1 − (p + g)/2) ln Λ", "86 × 0,909 = 78,16"],
                                            ["df", "p(g − 1)", "4"], ["Eigenvalue dari r_c", "r_c²/(1 − r_c²)", "0,597/0,403 = 1,48"]], kiri=[1, 2]),
        kalk([kk([["−(90−1−(4+2)÷2)"], "×", "ln", ["0.403"], ")", "="], "Hitung χ² Bartlett.", "78.164")], "χ² Bartlett"),
        jebak("ln, bukan log. log₁₀(0,403) = −0,395 memberi χ² yang salah."),
        latihan(q("Λ = 0,62, N = 60, p = 3, g = 2. Berapa χ² Bartlett?", -(60 - 1 - 2.5) * math.log(0.62), "−(60 − 1 − 2,5) ln 0,62 = 56,5 × 0,478 = 27,03.", 0.05),
                q("r_c = 0,60. Berapa eigenvalue?", 0.5625, "0,36/(1 − 0,36) = 0,5625.", 0.002)),
    )})

b3.append({
    "id": "h-skor", "judul": "Skor Z, cutting score, klasifikasi", "meta": "Latihan substitusi",
    "kenapa": f"<p>Pola soalnya tetap, diberi fungsi Z dan centroid, diminta {mk('menentukan kelompok objek baru')}. Selalu tulis tiga baris, skor, titik potong, keputusan.</p>",
    "blok": T(
        kertas("Z = 0,799 + 0,025(70) + 0,188(8) − 0,067(55) − 0,045(11) = −0,127<br>Z<sub>cut</sub> = (1,077 + (−1,346))/2 = −0,135<br>Karena Z̄<sub>Lancar</sub> > Z̄<sub>Macet</sub> dan Z = −0,127 > −0,135, objek diklasifikasikan Lancar."),
        latihan(q("Fungsi Z = −2,10 + 0,05X₁ + 0,30X₂. Objek X₁ = 30, X₂ = 4. Berapa Z?", -2.1 + 1.5 + 1.2, "−2,10 + 1,50 + 1,20 = 0,60."),
                q("Centroid A = 0,90 (n = 30) dan B = −0,60 (n = 45). Berapa Z<sub>cut</sub> berbobot?", (30 * -0.6 + 45 * 0.9) / 75, "(30(−0,60) + 45(0,90))/75 = (−18 + 40,5)/75 = 0,30.", 0.003),
                q("Dengan Z<sub>cut</sub> = 0,30 dan Z objek 0,60, objek masuk A (ketik 1) atau B (ketik 2)?", 1, "Centroid A lebih besar dan 0,60 > 0,30, jadi A.", 0)),
    )})

N3 = N11["m"]
b3.append({
    "id": "h-akurasi", "judul": "Akurasi, APER, Press's Q, C_pro untuk 2 dan 3 kelompok", "meta": "Hitungan dari confusion matrix",
    "kenapa": f"<p>Rumusnya sama untuk berapa pun kelompoknya. Yang berubah {mk('K di Press\'s Q dan banyak suku di C_pro')}.</p>",
    "blok": T(
        tabel(["Aktual \\ Prediksi", "Sangat Rentan", "Rentan", "Agak Rentan", "Total"],
              [["Sangat Rentan", *map(str, N3[0]), "26"], ["Rentan", *map(str, N3[1]), "16"], ["Agak Rentan", *map(str, N3[2]), "32"]], judul="Contoh tiga kelompok (EAS 2025 no 11)"),
        rumus(L(r"\begin{aligned}\text{Akurasi}&=\frac{23+10+28}{74}=\frac{61}{74}=«a»,\quad \text{APER}=«b»\\ Q&=\frac{[74-61(3)]^2}{74(3-1)}=\frac{(-109)^2}{148}=«q»\\ C_{pro}&=\left(\tfrac{26}{74}\right)^2+\left(\tfrac{16}{74}\right)^2+\left(\tfrac{32}{74}\right)^2=«c»\end{aligned}",
                a=n(N11["akurasi"], 3).replace(",", "{,}"), b=n(N11["aper"], 3).replace(",", "{,}"), q=n(N11["Q"], 2).replace(",", "{,}"), c=n(N11["cpro"], 3).replace(",", "{,}")), None),
        latihan(q("Confusion matrix 2 kelompok, [[40, 10], [5, 45]]. Akurasi (%)?", 85, "(40 + 45)/100 = 85%.", 0.1, "%"),
                q("Untuk matriks yang sama, berapa Press's Q?", 49, "[100 − 85(2)]²/100 = 4900/100 = 49.", 0.05),
                q("n₁ = 50, n₂ = 50. Berapa C_pro?", 0.5, "0,5² + 0,5² = 0,5.", 0.002)),
    )})

# =====================================================================
# BABAK 4 KONSEP KORESPONDENSI
# =====================================================================
b4 = []
b4.append({
    "id": "k-apa", "judul": "Apa itu analisis korespondensi", "meta": "Cerita pembuka tentang membuat peta dari tabel silang",
    "kenapa": f"""<p>Sebuah platform e-commerce punya tabel 4 × 5, kelompok usia pelanggan lawan metode pembayaran. Membaca 20 sel angka sekaligus itu melelahkan.
    Analisis korespondensi {mk('mengubah tabel itu menjadi peta dua dimensi')}. Kategori yang sering muncul bersama diletakkan berdekatan sehingga pola terlihat sekali pandang.</p>""",
    "blok": T(
        tabel(["Unsur", "Isi"], [["Jenis teknik", "Interdependensi, tidak ada variabel dependen"], ["Data", "Dua variabel kategorik (nominal atau ordinal) dalam tabel kontingensi I × J"],
                                 ["Hasil utama", "Plot korespondensi (perceptual map)"], ["Tujuan 1", "Mereduksi dimensi tabel kontingensi tanpa banyak kehilangan informasi"],
                                 ["Tujuan 2", "Menggambarkan kedekatan antar kategori baris, antar kategori kolom, dan antara baris dengan kolom"],
                                 ["Tujuan 3", "Menjelaskan secara visual pola asosiasi yang ditemukan uji χ²"],
                                 ["Ciri", "Tidak ada variabel dependen, tidak perlu asumsi distribusi, bersifat eksploratif"],
                                 ["Ukuran jarak", "Jarak chi-square (antar profil) dan jarak Euclidean (antar titik di plot)"]], kiri=[1]),
        tabel(["Bidang", "Baris × kolom"], [["Pemasaran", "Merek × atribut produk"], ["E-commerce", "Segmen pelanggan × metode pembayaran"], ["Manufaktur", "Jenis cacat × shift produksi"],
                                            ["Layanan", "Jenis keluhan × kanal pengaduan"], ["Pariwisata", "Asal wisatawan × jenis akomodasi"]], judul="Contoh penerapan", kiri=[1]),
        catat("Analisis korespondensi adalah teknik interdependensi untuk memetakan hubungan antar kategori dari dua variabel kategorik (nominal atau ordinal) ke ruang berdimensi rendah, biasanya dua dimensi, "
              "dengan hasil utama plot korespondensi."),
        jebak("Jawaban \"skala pengukuran\" untuk korespondensi adalah nominal atau ordinal (kategorik), bukan interval.", "Korespondensi tidak memprediksi apa pun, jadi tidak ada Y dan X."),
    )})

b4.append({
    "id": "k-profil", "judul": "Tabel kontingensi, massa, dan profil", "meta": "Bahan dasar sebelum peta",
    "kenapa": f"""<p>Kelompok usia 25–34 tahun berisi 190 orang, sedangkan ≥ 45 tahun hanya 120. Membandingkan frekuensi mentahnya tidak adil.
    Karena itu tiap baris diubah menjadi {mk('profil, yaitu proporsi di dalam baris itu')}. Profil rata-ratanya disebut massa atau centroid.</p>""",
    "blok": T(
        rumus(r"p_{ij}=\frac{n_{ij}}{n},\qquad r_i=\frac{n_{i\cdot}}{n},\qquad c_j=\frac{n_{\cdot j}}{n}", [["p_{ij}", "isi matriks korespondensi P"], ["r_i", "massa baris i"], ["c_j", "massa kolom j"]], "Matriks korespondensi dan massa"),
        rumus(r"\text{profil baris } i:\ \frac{n_{ij}}{n_{i\cdot}},\qquad \text{profil kolom } j:\ \frac{n_{ij}}{n_{\cdot j}}", None, "Profil"),
        rumus(r"d_{\chi^2}(i,i')=\sqrt{\sum_j\frac{\left(\frac{p_{ij}}{r_i}-\frac{p_{i'j}}{r_{i'}}\right)^2}{c_j}}", [["c_j", "massa kolom, pembagi yang memberi bobot lebih ke kategori jarang"]], "Jarak chi-square antar profil baris"),
        teks_ul("Massa adalah bobot kategori. Kategori yang sering muncul berbobot besar.", "Rata-rata semua profil baris sama dengan massa kolom (profil rata-rata).",
           "Makin jauh sebuah profil dari profil rata-rata, makin jauh titiknya dari pusat plot.", "Kategori harus saling lepas dan lengkap, satu objek hanya masuk satu sel."),
        jebak("Profil baris dibagi total baris, profil kolom dibagi total kolom. Jangan dibagi n.", "Massa adalah proporsi terhadap total n, bukan persen di dalam satu kategori."),
        latihan(q("Baris berisi 68, 40, 18, 6, 28 (total 160). Berapa profil sel pertama?", 0.425, "68/160 = 0,425."),
                q("Total kolom e-wallet 194 dari n = 640. Berapa massa kolomnya?", 0.303, "194/640 = 0,303.")),
    )})

b4.append({
    "id": "k-inersia", "judul": "Inersia, nilai singular, dan dimensi", "meta": "Seberapa besar hubungan dan berapa dimensi yang dibutuhkan",
    "kenapa": f"""<p>Inersia ibarat {mk('seberapa jauh profil-profil tersebar dari profil rata-rata')}. Kalau kedua variabel bebas, semua profil sama dengan rata-rata dan inersia nol.
    Inersia total ternyata sama dengan χ² dibagi n. Inersia ini dipecah ke beberapa dimensi lewat dekomposisi nilai singular (SVD).</p>""",
    "blok": T(
        rumus(r"\text{Inersia total}=\frac{\chi^2}{n}=\sum_k\lambda_k^2,\qquad K_{maks}=\min(I-1,\,J-1)", [[r"\lambda_k", "nilai singular dimensi k (di SPSS Singular Value)"], [r"\lambda_k^2", "inersia dimensi k (di SPSS Inertia)"]]),
        rumus(r"\tau_k=\frac{\lambda_k^2}{\sum\lambda^2}", [[r"\tau_k", "proporsi inersia dimensi k (di SPSS Proportion of Inertia)"]], "Proporsi inersia"),
        tabel(["Normalisasi SPSS", "Pemakaian"], [["Symmetrical (default)", "Baris dan kolom diperlakukan setara, paling cocok untuk biplot"],
                                                  ["Row principal", "Jarak antar baris di plot = jarak chi-square"], ["Column principal", "Jarak antar kolom di plot = jarak chi-square"]], kiri=[1]),
        jebak("Singular value bukan inersia. Inersia = singular value kuadrat, misalnya 0,399² = 0,159.", "Tabel 4 × 5 punya paling banyak min(3, 4) = 3 dimensi, bukan 4."),
        latihan(q("Tabel 3 × 6. Berapa dimensi maksimum?", 2, "min(2, 5) = 2."), q("χ² = 64, n = 400. Berapa inersia total?", 0.16, "64/400 = 0,16.", 0.001)),
    )})

b4.append({
    "id": "k-kebaikan", "judul": "Kebaikan plot, proporsi inersia, kontribusi, kualitas", "meta": "Tiga ukuran yang sering tertukar",
    "kenapa": f"""<p>Plot dua dimensi hanya ringkasan. Tiga ukuran memastikan ringkasan itu bisa dipercaya. {mk('Proporsi inersia untuk plot secara keseluruhan')},
    kontribusi untuk arti dimensi, kualitas untuk ketepatan posisi tiap titik.</p>""",
    "blok": T(
        tabel(["Ukuran", "Nama di SPSS", "Dibaca", "Patokan"], [
            ["Proporsi inersia", "Summary, Proportion of Inertia", "Persen informasi tabel yang tertangkap dimensi", "τ₁ + τ₂ ≥ 70–80% berarti plot baik"],
            ["Kontribusi titik ke dimensi", "Of Point to Inertia of Dimension", "Seberapa besar titik membentuk arti dimensi. Jumlah satu kolom = 1", "> 1/I (baris) atau > 1/J (kolom)"],
            ["Kualitas titik", "Of Dimension to Inertia of Point, kolom Total", "Seberapa baik titik terwakili di plot dua dimensi", "Mendekati 1 akurat, < 0,5 hati-hati"]], kiri=[1, 2, 3]),
        jebak("Kontribusi dibaca per kolom dimensi (titik mana yang membentuk dimensi). Kualitas dibaca per baris titik (dimensi mana yang menjelaskan titik).",
              "Batas kontribusi kategori usia adalah 1/4 = 0,250, sedangkan untuk metode pembayaran 1/5 = 0,200."),
    )})

b4.append({
    "id": "k-plot", "judul": "Membaca plot dan menghitung jarak", "meta": "Kedekatan titik di peta",
    "kenapa": f"""<p>Titik pusat (0, 0) adalah profil rata-rata. Titik yang jauh dari pusat berarti profilnya khas. {mk('Kategori baris dan kolom yang searah dari pusat dan berdekatan berasosiasi kuat')}.
    Supaya tidak menebak dari kesan mata, kedekatan dihitung dengan jarak Euclidean dari skor dimensi 1 dan 2.</p>""",
    "blok": T(
        rumus(r"d(i,j)=\sqrt{(x_{i1}-y_{j1})^2+(x_{i2}-y_{j2})^2}", [["(x_{i1}, x_{i2})", "skor baris i (Overview Row Points)"], ["(y_{j1}, y_{j2})", "skor kolom j (Overview Column Points)"]], "Jarak Euclidean"),
        teks_ul("Antar kategori dalam satu variabel, titik berdekatan berarti profilnya serupa.", "Kategori yang berseberangan terhadap pusat jarang muncul bersama.",
           "Arti dimensi ditentukan oleh titik berkontribusi besar.", "Periksa kualitas dulu, titik berkualitas rendah bisa tampak dekat padahal tidak.",
           "Pada normalisasi symmetrical, jarak baris ke kolom bersifat pendekatan, dikonfirmasi dengan profil dan arah dari pusat."),
        kalk([kk([["√((A−C)²+(B−D)²)"]], "Ketik dengan ALPHA, A dan B skor baris, C dan D skor kolom."), kk(["CALC"], "Isi empat angka, tekan = tiap kali."),
              kk(["CALC"], "Ganti pasangan titik tanpa mengetik ulang rumus.")], "Jarak Euclidean dengan CALC"),
        latihan(q("Titik baris (0,368; 0,625) dan kolom (0,457; 0,878). Berapa jaraknya?", math.hypot(0.368 - 0.457, 0.625 - 0.878), "√(0,089² + 0,253²) = √0,0719 = 0,268.", 0.002)),
    )})

b4.append({
    "id": "k-mca", "judul": "Asumsi korespondensi dan MCA", "meta": "Syarat data dan perluasan ke tiga variabel atau lebih",
    "kenapa": f"<p>Korespondensi hampir tanpa asumsi distribusi, tetapi tetap punya syarat data. Untuk {mk('tiga variabel kategorik atau lebih')}, dipakai multiple correspondence analysis.</p>",
    "blok": T(
        tabel(["No", "Asumsi", "Arti"], [["1", "Data kategorik berupa frekuensi", "Sel berisi hitungan nonnegatif, kategori saling lepas dan lengkap"],
                                          ["2", "Observasi saling bebas", "Setiap objek dihitung satu kali"], ["3", "Ada hubungan antar variabel", "Uji χ² signifikan agar plot bermakna"],
                                          ["4", "Frekuensi harapan memadai", "Tidak lebih dari 20% sel dengan E < 5 dan tidak ada E < 1"],
                                          ["5", "Kategori jarang dihindari", "Kategori bermassa sangat kecil mendistorsi plot, gabungkan bila wajar"],
                                          ["6", "Tanpa asumsi distribusi", "Eksploratif, tidak perlu normalitas maupun linearitas"]], kiri=[1, 2]),
        tabel(["MCA", "Isi"], [["Data", "Tiga variabel kategorik atau lebih, dianalisis per responden, bukan tabel dua arah"],
                               ["Matriks indikator Z", "Matriks 0/1 dengan J kolom (total kategori semua variabel)"], ["Matriks Burt B", "Berisi semua tabel silang dua arah antar variabel"],
                               ["Koreksi inersia", "Inersia total MCA terlalu besar sehingga proporsi tampak kecil, dikoreksi dengan Benzécri atau Greenacre"],
                               ["SPSS", "Analyze ▸ Dimension Reduction ▸ Optimal Scaling, All variables are multiple nominal"],
                               ["Output", "Model Summary (Cronbach's Alpha, eigenvalue, inersia), Discrimination Measures, Joint Plot of Category Points"],
                               ["Contoh", "Usia 18–29, dompet digital, sering belanja, dan produk fashion berdekatan, muncul bersama. Kedekatan ini eksploratif, bukan sebab-akibat"]], kiri=[1]),
    )})

# =====================================================================
# BABAK 5 OUTPUT E-COMMERCE
# =====================================================================
b5 = []
O = E["O"]; BR, KL = E["baris"], E["kolom"]
b5.append({
    "id": "e-kasus", "judul": "Studi kasus usia pelanggan dan metode pembayaran", "meta": "Data dan langkah SPSS",
    "kenapa": f"""<p>Platform e-commerce ingin tahu apakah pilihan metode pembayaran berkaitan dengan kelompok usia pelanggan, untuk menyusun promo pembayaran yang tepat sasaran.
    Data {mk('640 pelanggan')} diringkas dalam tabel kontingensi 4 × 5.</p>""",
    "blok": T(
        tabel(["Variabel", "Kategori"], [["Usia (baris)", "< 25 th, 25–34 th, 35–44 th, ≥ 45 th"], ["Metode (kolom)", "E-wallet, Paylater, Transfer bank, Kartu kredit, COD"],
                                         ["Frekuensi", "Banyak pelanggan tiap sel (variabel bobot)"]], kiri=[1]),
        dialog("Correspondence Analysis", "Data ▸ Weight Cases, lalu Analyze ▸ Dimension Reduction ▸ Correspondence Analysis", [
            {"l": "Weight cases by", "v": "Frekuensi", "a": "Data dimasukkan tiga kolom (usia, metode, frekuensi), jadi frekuensi harus dijadikan bobot dulu."},
            {"l": "Row", "v": "Usia(1 4)", "a": "Define Range 1 sampai 4."}, {"l": "Column", "v": "Metode(1 5)"},
            {"seksi": "Model"}, {"l": "Dimensions in solution", "v": "2"}, {"radio": ["Chi square", "Euclidean"], "v": "Chi square", "l": "Distance"},
            {"radio": ["Symmetrical", "Row principal", "Column principal"], "v": "Symmetrical", "l": "Normalization", "a": "Default, cocok untuk biplot."},
            {"seksi": "Statistics dan Plots"}, {"cek": True, "l": "Correspondence table, Overview row/column points, Row/Column profiles"}, {"cek": True, "l": "Biplot"}]),
        teks("<p>Uji χ² dijalankan terpisah lewat Analyze ▸ Descriptive Statistics ▸ Crosstabs dengan centang Chi-square dan Expected count.</p>"),
    )})

ct = [[BR[i], *[str(int(x)) for x in O[i]], str(int(E["rt"][i]))] for i in range(4)] + [["Active Margin", *[str(int(x)) for x in E["ct"]], "640"]]
b5.append({
    "id": "e-tabel", "judul": "Correspondence Table", "meta": "Membaca frekuensi mentah",
    "kenapa": f"<p>Sebelum menghitung apa pun, cari {mk('angka terbesar di tiap baris')}. Itu dugaan awal pasangan kategori yang berasosiasi.</p>",
    "blok": T(
        spss("Correspondence Table", [["Usia", *KL, "Active Margin"]], ct, baca=[
            "< 25 dan 25–34 tahun paling banyak memakai e-wallet (68 dan 72) serta paylater.", "35–44 tahun paling banyak transfer bank (48) dan kartu kredit (38).",
            "≥ 45 tahun didominasi COD (50) dan transfer bank (34).", "Pola ini masih dugaan, perlu uji χ² dan plot."]),
    )})

Ex = E["E"]
b5.append({
    "id": "e-chi", "judul": "Expected Count dan uji χ² independensi", "meta": "Syarat wajib sebelum plot ditafsirkan",
    "kenapa": f"<p>Kalau usia dan metode pembayaran saling bebas, plot tidak bermakna. Jadi {mk('uji independensi dilakukan lebih dulu')}.</p>",
    "blok": T(
        rumus(r"E_{ij}=\frac{n_{i\cdot}\,n_{\cdot j}}{n},\qquad \chi^2=\sum_i\sum_j\frac{(O_{ij}-E_{ij})^2}{E_{ij}},\qquad df=(I-1)(J-1)", None, "Frekuensi harapan dan statistik uji"),
        spss("Expected Count", [["Usia", *KL]], [[BR[i], *[n(x, 1) for x in Ex[i]]] for i in range(4)]),
        spss("Chi-Square Tests", [["", "Value", "df", "Asymp. Sig. (2-sided)"]], [["Pearson Chi-Square", "135,620ᵃ", "12", {"v": "0,000", "hl": True}], ["Likelihood Ratio", "139,090", "12", "0,000"], ["N of Valid Cases", "640", "", ""]],
             cat="a. 0 cells (0,0%) have expected count less than 5. The minimum expected count is 15,75.", baca=[
                 "E sel pertama = 160 × 194/640 = 48,5.", "Semua E ≥ 5 (terkecil 15,75), syarat χ² terpenuhi.", "df = (4 − 1)(5 − 1) = 12."]),
        uji([["Hipotesis", "H₀: usia pelanggan dan metode pembayaran saling bebas (tidak berhubungan)<br>H₁: usia pelanggan dan metode pembayaran berhubungan"],
             ["Tingkat signifikansi", "α = 0,05"], ["Statistik uji", "χ² = 135,620, df = 12, Sig. = 0,000"],
             ["Daerah penolakan", f"H₀ ditolak jika χ² > χ²(0,05; 12) = {n(E['chitab'], 3)} atau Sig. < 0,05"],
             ["Keputusan", "135,620 > 21,026 dan 0,000 < 0,05, H₀ ditolak"], ["Kesimpulan", "Usia pelanggan dan metode pembayaran berhubungan, analisis korespondensi layak dilanjutkan"]]),
        rumus(r"V=\sqrt{\frac{\chi^2}{n\,\min(I-1,J-1)}}=\sqrt{\frac{135{,}620}{640\times3}}=0{,}266", None, "Cramér's V, kekuatan hubungan (sedang)"),
        jebak("H₀ uji χ² adalah saling bebas. Menolak H₀ berarti berhubungan, dan itulah yang diharapkan.", "Expected count bukan bagian output Correspondence, tetapi dari Crosstabs."),
        latihan(q("Berapa E untuk sel ≥ 45 th dan COD? (total baris 120, kolom 122)", 120 * 122 / 640, "120 × 122/640 = 22,875.", 0.01),
                q("Berapa sumbangan χ² sel itu jika O = 50?", (50 - 22.875) ** 2 / 22.875, "(50 − 22,875)²/22,875 = 32,16.", 0.05)),
    )})

rp, cp = E["rp"], E["cp"]
b5.append({
    "id": "e-rowprof", "judul": "Row Profiles", "meta": "Komposisi metode pembayaran tiap kelompok usia",
    "kenapa": f"<p>Profil baris menjawab {mk('dari pelanggan usia tertentu, berapa persen memakai tiap metode')}. Baris Mass di bawah adalah profil rata-rata pembandingnya.</p>",
    "blok": T(
        spss("Row Profiles", [["Usia", *KL, "Active Margin"]], [[BR[i], *[s3(x) for x in rp[i]], "1,000"] for i in range(4)] + [["Mass", *[s3(x) for x in E["c"]], ""]], baca=[
            "Rata-rata 30,3% pelanggan memakai e-wallet dan 19,1% COD.", "< 25 tahun, 42,5% e-wallet, jauh di atas rata-rata.",
            "≥ 45 tahun, 41,7% COD, lebih dari dua kali rata-rata.", f"Profil ≥ 45 tahun paling menyimpang dari rata-rata (jarak chi-square ke centroid {n(E['dcent'][3], 3)}), jadi titiknya terjauh dari pusat plot."]),
        catat("Pelanggan muda (< 25 tahun) cenderung memakai e-wallet (42,5%) melebihi rata-rata 30,3%, sedangkan pelanggan ≥ 45 tahun cenderung COD (41,7%) melebihi rata-rata 19,1%."),
    )})

b5.append({
    "id": "e-colprof", "judul": "Column Profiles", "meta": "Komposisi usia tiap metode pembayaran",
    "kenapa": f"<p>Profil kolom menjawab {mk('dari pengguna metode tertentu, berapa persen dari tiap kelompok usia')}. Kolom Mass adalah profil usia rata-rata.</p>",
    "blok": T(
        spss("Column Profiles", [["Usia", *KL, "Mass"]], [[BR[i], *[s3(cp[i][j]) for j in range(5)], s3(E["r"][i])] for i in range(4)] + [["Active Margin", *["1,000"] * 5, ""]], baca=[
            "Rata-rata 25,0% pelanggan < 25 tahun dan 18,8% berusia ≥ 45 tahun.", "E-wallet dan paylater didominasi 25–34 tahun (37,1% dan 41,8%).",
            "Kartu kredit paling banyak dipakai 35–44 tahun (45,2%).", "COD paling banyak oleh ≥ 45 tahun (41,0%), padahal massa kelompok ini hanya 18,8%."]),
        jebak("Profil baris dijumlah per baris = 1, profil kolom dijumlah per kolom = 1. Cek ini untuk tahu tabel mana yang sedang dibaca."),
    )})

sv, inr, pr = E["sv"], E["inr"], E["prop"]
cum = [sum(pr[:k + 1]) for k in range(3)]
b5.append({
    "id": "e-summary", "judul": "Summary, inersia dan kebaikan plot", "meta": "Berapa persen informasi yang tertangkap plot dua dimensi",
    "kenapa": f"<p>Tabel Summary memberi angka paling sering ditanya, {mk('persen keragaman yang dijelaskan dua dimensi')}.</p>",
    "blok": T(
        spss("Summary", [["Dimension", "Singular Value", "Inertia", "Chi Square", "Sig.", {"v": "Proportion of Inertia", "c": 2}], ["", "", "", "", "", "Accounted for", "Cumulative"]],
             [[str(k + 1), s3(sv[k]), s3(inr[k]), "", "", s3(pr[k]), {"v": s3(cum[k]), "hl": k == 1}] for k in range(3)] + [["Total", "", s3(E["tot"]), "135,620", "0,000ᵃ", "1,000", "1,000"]],
             cat="a. 12 degrees of freedom", baca=["K maksimum = min(3, 4) = 3.", "Inertia = singular value², 0,399² = 0,159.", "Inersia total 0,212 = 135,620/640.",
                                                    "Dimensi 1 menjelaskan 75,2%, dimensi 2 24,5%, kumulatif 99,7%."]),
        uji([["Permasalahan", "Apakah plot dua dimensi cukup mewakili tabel kontingensi?"], ["Ukuran", "Proporsi inersia kumulatif dua dimensi"],
             ["Hitungan", "(0,159 + 0,052)/0,212 = 0,997"], ["Patokan", "≥ 70–80% berarti plot baik"], ["Kesimpulan", "Dua dimensi menjelaskan 99,7% inersia total, plot sangat baik mewakili tabel"]], "Bukan uji hipotesis, tetapi tetap ditulis runtut"),
        jebak("Kalau soal tidak memberi kolom Proportion, hitung Inertia dimensi dibagi Inertia total.", "Chi Square di baris Total sama dengan Pearson χ² di Crosstabs."),
        latihan(q("Singular value dimensi 1 = 0,50 dan inersia total 0,30. Berapa proporsi dimensi 1 (%)?", 83.33, "0,50² = 0,25, lalu 0,25/0,30 = 83,3%.", 0.1, "%")),
    )})


def ov(sc, mass, inp, ct, q, lab, batas):
    rows = []
    for i, nm in enumerate(lab):
        rows.append([nm, s3(mass[i]), s3(sc[i][0]), s3(sc[i][1]), s3(inp[i]), {"v": s3(ct[i][0]), "hl": ct[i][0] > batas}, {"v": s3(ct[i][1]), "hl": ct[i][1] > batas},
                     s3(q[i][0]), s3(q[i][1]), s3(q[i][0] + q[i][1])])
    rows.append(["Active Total", "1,000", "", "", s3(E["tot"]), "1,000", "1,000", "", "", ""])
    return rows


OVH = [["", "Mass", {"v": "Score in Dimension", "c": 2}, "Inertia", {"v": "Of Point to Inertia of Dimension", "c": 2}, {"v": "Of Dimension to Inertia of Point", "c": 3}],
       ["", "", "1", "2", "", "1", "2", "1", "2", "Total"]]
b5.append({
    "id": "e-row", "judul": "Overview Row Points", "meta": "Posisi, kontribusi, dan kualitas kategori usia",
    "kenapa": f"<p>Tabel ini paling padat. Bacalah {mk('per blok kolom')}, skor untuk posisi di plot, kontribusi untuk arti dimensi, kualitas untuk kepercayaan posisi.</p>",
    "blok": T(
        spss("Overview Row Pointsᵃ", [["Usia"] + OVH[0][1:], OVH[1]], ov(E["scR"], E["r"], E["inR"], E["ctR"], E["qR"], BR, 0.25), cat="a. Symmetrical normalization. Sel kuning, kontribusi di atas rata-rata 1/4 = 0,250.",
             baca=["Dimensi 1 dibentuk terutama oleh ≥ 45 tahun (0,512) yang berseberangan dengan < 25 tahun (0,217, skor negatif). Dimensi ini membedakan pelanggan muda dan senior.",
                   "Dimensi 2 dibentuk terutama oleh 35–44 tahun (0,456) dan < 25 tahun (0,260).", "Kualitas semua titik ≥ 0,990, posisi semua kategori usia akurat.",
                   "Inertia titik dijumlah = 0,212, sama dengan inersia total."]),
        jebak("Kolom Of Point to Inertia of Dimension dijumlah ke bawah = 1. Kolom Of Dimension to Inertia of Point dijumlah ke samping = Total (kualitas)."),
    )})
b5.append({
    "id": "e-col", "judul": "Overview Column Points", "meta": "Posisi, kontribusi, dan kualitas metode pembayaran",
    "kenapa": f"<p>Cara bacanya sama, hanya {mk('batas kontribusinya 1/5 = 0,200')} karena ada lima kategori kolom.</p>",
    "blok": T(
        spss("Overview Column Pointsᵃ", [["Metode"] + OVH[0][1:], OVH[1]], ov(E["scC"], E["c"], E["inC"], E["ctC"], E["qC"], KL, 0.2), cat="a. Symmetrical normalization. Sel kuning, kontribusi di atas 1/5 = 0,200.",
             baca=["Dimensi 1 dibentuk oleh e-wallet (0,270) dan paylater (0,248) di sisi negatif, berseberangan dengan COD (0,267) di sisi positif.",
                   "Dimensi 2 dibentuk oleh kartu kredit (0,443) yang berseberangan dengan COD (0,469).",
                   "E-wallet dan paylater hampir seluruhnya dijelaskan dimensi 1 (0,991 dan 0,981). Kartu kredit lebih banyak dijelaskan dimensi 2 (0,677)."]),
        catat("Dimensi 1 dapat dinamai digital lawan konvensional (e-wallet dan paylater lawan COD), dimensi 2 membedakan pembayaran berbasis bank (kartu kredit) dan tunai (COD)."),
    )})

jr = E["jarak"]
dekat = [KL[min(range(5), key=lambda j: jr[i][j])] for i in range(4)]
off = {"< 25 th": (8, 16), "25–34 th": (8, -8), "35–44 th": (-8, -8), "≥ 45 th": (8, 16)}
offc = {"E-wallet": (6, 18), "Paylater": (-8, 16), "Transfer bank": (8, 16), "Kartu kredit": (8, -8), "COD": (-8, -8)}
b5.append({
    "id": "e-plot", "judul": "Biplot, jarak Euclidean, dan kesimpulan", "meta": "Peta akhir dan siapa dekat dengan siapa",
    "kenapa": f"<p>Semua angka tadi akhirnya digambar. Lalu {mk('kedekatan dipastikan dengan matriks jarak')}, bukan kesan mata.</p>",
    "blok": T(
        {"t": "grafik", "judul": "Row and Column Points (Symmetrical Normalization)", "tinggi": 420, "cfg": {
            "x": [-1.2, 1.2], "y": [-0.9, 0.9], "xl": "Dimensi 1 (75,2%)", "yl": "Dimensi 2 (24,5%)", "nol": True, "dx": 1, "dy": 1,
            "leg": [["var(--k1)", "Usia"], ["var(--k6)", "Metode pembayaran"]],
            "layer": [{"type": "pts", "color": "var(--k1)", "pts": [[E["scR"][i][0], E["scR"][i][1], BR[i], *off[BR[i]]] for i in range(4)]},
                      {"type": "pts", "shape": "seg", "color": "var(--k6)", "pts": [[E["scC"][j][0], E["scC"][j][1], KL[j], *offc[KL[j]]] for j in range(5)]}]}},
        spss("Matriks jarak Euclidean (dimensi 1 dan 2)", [["Usia", *KL, "Terdekat"]], [[BR[i], *[{"v": s3(jr[i][j]), "hl": KL[j] == dekat[i]} for j in range(5)], dekat[i]] for i in range(4)]),
        rumus(r"d(35\text{–}44,\ \text{kartu kredit})=\sqrt{(0{,}368-0{,}457)^2+(0{,}625-0{,}878)^2}=0{,}268", None, "Contoh"),
        teks_ul("Kuadran kiri, < 25 dan 25–34 tahun dekat e-wallet dan paylater (pembayaran digital).", "Kanan atas, 35–44 tahun dekat kartu kredit dan transfer bank.",
           "Kanan bawah, ≥ 45 tahun dekat COD.", "< 25 tahun hampir sama dekat dengan paylater (0,415) dan e-wallet (0,443).",
           f"Jarak chi-square antar profil < 25 dan 25–34 tahun hanya {n(E['d_r12'], 3)}, profil keduanya mirip."),
        catat("Usia pelanggan berhubungan dengan metode pembayaran (χ² = 135,620, Sig. 0,000). Plot dua dimensi menjelaskan 99,7% inersia. "
              "Pelanggan < 35 tahun berasosiasi dengan e-wallet dan paylater, 35–44 tahun dengan kartu kredit dan transfer bank, ≥ 45 tahun dengan COD. "
              "Saran, promo dompet digital dan paylater untuk pelanggan muda, promo kartu kredit untuk 35–44 tahun, dan kemudahan COD untuk pelanggan senior."),
        latihan(q("Berapa jarak ≥ 45 th (1,044; −0,537) ke COD (0,748; −0,749)?", math.hypot(1.044 - 0.748, -0.537 + 0.749), "√(0,296² + 0,212²) = 0,364.", 0.002)),
    )})

# =====================================================================
# BABAK 6 HITUNG KORESPONDENSI
# =====================================================================
b6 = []
b6.append({
    "id": "hk-chi", "judul": "E, χ², df, inersia total, Cramér's V", "meta": "Hitungan dari tabel kontingensi",
    "kenapa": f"<p>Soal hitung korespondensi hampir selalu dimulai dari tabel kontingensi kecil. {mk('Urutannya tetap')}, total, E, sumbangan χ² tiap sel, jumlahkan, df, putuskan.</p>",
    "blok": T(
        tabel(["Langkah", "Rumus"], [["1. Total baris, kolom, n", "n<sub>i·</sub>, n<sub>·j</sub>, n"], ["2. Frekuensi harapan", "E = total baris × total kolom / n"],
                                     ["3. Sumbangan sel", "(O − E)²/E"], ["4. χ²", "jumlah semua sumbangan sel"], ["5. df", "(I − 1)(J − 1)"],
                                     ["6. Inersia total", "χ²/n"], ["7. Cramér's V", "√(χ²/(n · min(I − 1, J − 1)))"]], kiri=[1]),
        kartu("Contoh mini 2 × 2", "<p>O = [[30, 20], [10, 40]], n = 100. Total baris 50, 50, total kolom 40, 60. E = [[20, 30], [20, 30]]. "
              "χ² = 10²/20 + 10²/30 + 10²/20 + 10²/30 = 5 + 3,333 + 5 + 3,333 = 16,667. df = 1, χ²(0,05; 1) = 3,841, H₀ ditolak. Inersia total 0,167.</p>"),
        latihan(q("O = [[25, 15], [15, 45]]. Berapa E sel pertama?", 16, "Total baris 40, total kolom 40, n = 100. E = 40 × 40/100 = 16."),
                q("Lanjutkan, berapa χ² total?", (25 - 16) ** 2 / 16 + (15 - 24) ** 2 / 24 + (15 - 24) ** 2 / 24 + (45 - 36) ** 2 / 36,
                  "E = [[16, 24], [24, 36]]. χ² = 81/16 + 81/24 + 81/24 + 81/36 = 5,0625 + 3,375 + 3,375 + 2,25 = 14,06.", 0.02),
                q("Tabel 3 × 4 dengan χ² = 30 dan n = 300. Berapa Cramér's V?", math.sqrt(30 / 300 / 2), "√(30/(300 × 2)) = √0,05 = 0,224.", 0.002)),
    )})
b6.append({
    "id": "hk-inersia", "judul": "Profil, singular value, dan persen inersia", "meta": "Melengkapi tabel Summary yang dikosongkan",
    "kenapa": f"<p>Soal sering menghapus satu kolom tabel Summary. {mk('Hubungan sv² = inersia dan inersia/total = proporsi')} cukup untuk mengisinya.</p>",
    "blok": T(
        tabel(["Diketahui", "Dicari", "Rumus"], [["Singular value", "Inertia", "sv²"], ["Inertia", "Singular value", "√inertia"], ["Inertia tiap dimensi", "Proportion", "inertia/total"],
                                                 ["χ² dan n", "Inersia total", "χ²/n"], ["Proportion dua dimensi", "Persen keragaman", "τ₁ + τ₂"]], kiri=[2]),
        latihan(q("Singular value 0,30 dan 0,20, total inersia 0,14. Berapa persen kumulatif dua dimensi?", (0.09 + 0.04) / 0.14 * 100, "(0,09 + 0,04)/0,14 = 92,9%.", 0.15, "%"),
                q("Inertia dimensi 2 = 0,052. Berapa singular value?", math.sqrt(0.052), "√0,052 = 0,228.", 0.002)),
    )})
b6.append({
    "id": "hk-jarak", "judul": "Jarak Euclidean dan jarak chi-square", "meta": "Dua jarak, dua kegunaan",
    "kenapa": f"<p>Jarak Euclidean dipakai di plot (dari skor). {mk('Jarak chi-square dipakai antar profil')} (dari tabel profil, dibagi massa kolom).</p>",
    "blok": T(
        rumus(L(r"d_{\chi^2}(<25,\,25\text{–}34)=\sqrt{\frac{(0{,}425-0{,}379)^2}{0{,}303}+\frac{(0{,}250-0{,}242)^2}{0{,}172}+\frac{(0{,}113-0{,}158)^2}{0{,}203}+\frac{(0{,}037-0{,}126)^2}{0{,}131}+\frac{(0{,}175-0{,}095)^2}{0{,}191}}=«d»",
                d=n(E["d_r12"], 3).replace(",", "{,}")), None, "Contoh jarak chi-square dua profil baris"),
        latihan(q("Profil dua baris [0,6; 0,4] dan [0,3; 0,7], massa kolom [0,5; 0,5]. Berapa jarak chi-square?", math.sqrt(0.09 / 0.5 + 0.09 / 0.5), "√(0,09/0,5 + 0,09/0,5) = √0,36 = 0,6.", 0.002),
                q("Titik (−1,019; −0,268) dan (−1,133; −0,306). Jarak Euclidean?", math.hypot(0.114, 0.038), "√(0,114² + 0,038²) = 0,120.", 0.002)),
    )})

# =====================================================================
# BABAK 7 BEDAH EAS 2025
# =====================================================================
b7 = []
b7.append({
    "id": "eas-dis", "judul": "EAS 2025 Sesi 1 no 7–11, diskriminan", "meta": "Tabel perbandingan dan ketepatan klasifikasi",
    "kenapa": f"<p>Lima soal pertama berupa {mk('melengkapi tabel diskriminan lawan regresi logistik')}, jawabannya ada di langkah 1.4.</p>",
    "blok": T(
        tabel(["No", "Aspek", "Diskriminan", "Regresi logistik"], [["7a", "Skala respons", "Nominal atau ordinal (kategorik)", "Nominal atau ordinal (kategorik)"],
                                                                     ["7b", "Skala prediktor", "Interval atau rasio (metrik)", "Metrik maupun kategorik"],
                                                                     ["8", "Asumsi", "Normal multivariat, kovarians homogen", "Tanpa asumsi normal dan homogen"],
                                                                     ["9", "Fungsi", "Z = a₀ + a₁X₁ + … + aₚXₚ", "ln[π/(1 − π)] = β₀ + β₁X₁ + … + βₚXₚ"],
                                                                     ["10", "Estimasi", "Pendekatan Fisher, eigen W⁻¹B", "Maximum likelihood"]], kiri=[2, 3]),
        tabel(["Aktual \\ Prediksi", "Sangat Rentan", "Rentan", "Agak Rentan", "Total"], [["Sangat Rentan", "23", "3", "0", "26"], ["Rentan", "1", "10", "5", "16"], ["Agak Rentan", "2", "2", "28", "32"], ["Total", "26", "15", "33", "74"]],
              judul="No 11, klasifikasi indeks kerentanan pangan 2022"),
        kertas(f"Akurasi = (23 + 10 + 28)/74 = 61/74 = {pct(N11['akurasi'])}<br>APER = (3 + 0 + 1 + 5 + 2 + 2)/74 = 13/74 = {pct(N11['aper'])}<br>"
               f"Interpretasinya, fungsi diskriminan tepat mengklasifikasikan {pct(N11['akurasi'])} wilayah. Ketepatan tertinggi pada Sangat Rentan ({pct(N11['per'][0])}) dan Agak Rentan ({pct(N11['per'][2])}), terendah pada Rentan ({pct(N11['per'][1])}), "
               f"karena 5 wilayah Rentan tertebak Agak Rentan. Akurasi melebihi 1,25 C<sub>pro</sub> = {n(1.25 * N11['cpro'], 3)} dan Press's Q = {n(N11['Q'], 2)} > 3,841, jadi lebih baik dari tebakan acak.", "Jawaban no 11"),
    )})
md = MN["jarak"]
b7.append({
    "id": "eas-ko", "judul": "EAS 2025 Sesi 1 no 12–15, korespondensi", "meta": "Konsep dan jarak terdekat",
    "kenapa": f"<p>No 12 dan 13 konsep, jawabannya {mk('kategorik (nominal atau ordinal) dan jarak chi-square')}. No 14 dan 15 membaca overview lalu menghitung jarak.</p>",
    "blok": T(
        tabel(["Usia", "Mass", "Dim 1", "Dim 2"], [[k, "", n(v[0], 3), n(v[1], 3)] for k, v in MN["row"].items()], judul="Overview Row Points (skor)"),
        tabel(["Minuman", "Dim 1", "Dim 2"], [[k, n(v[0], 3), n(v[1], 3)] for k, v in MN["col"].items()], judul="Overview Column Points (skor)"),
        tabel(["Usia", "Kopi", "Teh", "Jus"], [[r, *[{"v": s3(md[r][c])} if False else s3(md[r][c]) for c in ["Kopi", "Teh", "Jus"]]] for r in MN["row"]], judul="Matriks jarak Euclidean"),
        kertas(f"No 14, usia &lt;20 tahun cenderung menyukai jus (jarak {s3(md['<20 Tahun']['Jus'])}), usia 20–30 tahun cenderung menyukai teh (jarak {s3(md['20–30 Tahun']['Teh'])}).<br>"
               f"No 15, jarak ke kopi, &gt;30–50 tahun {s3(md['>30–50 Tahun']['Kopi'])} dan &gt;50 tahun {s3(md['>50 Tahun']['Kopi'])}. Terdekat &gt;30–50 tahun, walaupun &gt;50 tahun hampir sama dekat.", "Jawaban"),
        jebak("No 15 sengaja dibuat tipis. Di plot, >50 tahun tampak lebih dekat ke kopi karena searah sumbu, tetapi hitungan menunjuk >30–50 tahun. Selalu hitung."),
    )})
b7.append({
    "id": "eas-case", "judul": "EAS 2025 case study 2, AKM literasi dan numerasi", "meta": "Peta langkah jawaban a sampai g",
    "kenapa": f"<p>Case study ini adalah {mk('urutan lengkap analisis korespondensi')}. Di ujian tertutup, outputnya akan tercetak, jadi tinggal mengikuti urutan babak 5.</p>",
    "blok": T(
        tabel(["Bagian soal", "Yang dikerjakan", "Contoh di halaman ini"], [
            ["1 Tabel kontingensi", "Silangkan kategori literasi × numerasi, cari angka terbesar tiap baris", "5.2"],
            ["2 Uji inferensia", "Uji χ² independensi lengkap dengan H₀, H₁, α, statistik uji, daerah penolakan, keputusan, kesimpulan", "5.3"],
            ["3a Profil baris", "Bandingkan profil dengan baris Mass", "5.4"], ["3b Profil kolom", "Bandingkan dengan kolom Mass", "5.5"],
            ["3c Persen keragaman", "Kumulatif Proportion of Inertia dua dimensi", "5.6"], ["3d Plot", "Gambar titik baris dan kolom dari skor", "5.9"],
            ["3e Jarak Euclidean", "Matriks jarak baris ke kolom", "5.9 dan 6.3"], ["3f Interpretasi", "Pasangan terdekat dan arti dimensi", "5.7 sampai 5.9"],
            ["3g Saran", "Kebijakan yang menyasar pasangan kategori terdekat", "5.9"]], kiri=[1]),
        kartu("Pola jawaban saran", "<p>Kalau kategori literasi rendah dekat dengan numerasi rendah, sarannya program penguatan literasi dan numerasi dijalankan bersamaan di sekolah yang sama, "
              "karena kedua kemampuan bergerak searah.</p>"),
    )})

# =====================================================================
# BABAK 8 SIMULASI
# =====================================================================
b8 = []
b8.append({
    "id": "sim-a", "judul": "Simulasi paket A, konsep (soal 1–15)", "meta": "Jawab singkat, lalu cek. Kosongkan lalu tekan Cek untuk melihat kunci",
    "kenapa": "<p>Paket ini meniru soal isian konsep. Jawaban teks dicek dengan kata kunci, jadi jika ditandai belum cocok, bandingkan sendiri dengan kunci.</p>",
    "blok": T(sim("Paket A", 1,
                  cek_teks("Analisis diskriminan termasuk teknik dependensi atau interdependensi?", "Dependensi", ["dependensi"], "Ada variabel respons kategorik dan prediktor metrik."),
                  cek_teks("Skala pengukuran variabel respons pada analisis diskriminan adalah …", "Kategorik (nominal atau ordinal)", ["nominal", "kategorik", "nonmetrik", "ordinal"]),
                  cek_teks("Skala pengukuran variabel prediktor pada analisis diskriminan adalah …", "Metrik (interval atau rasio)", ["metrik", "interval", "rasio"]),
                  cek_angka("Ada 4 kelompok dan 3 prediktor. Banyak fungsi diskriminan maksimum?", 3, "min(3, 3) = 3."),
                  cek_teks("Metode estimasi parameter regresi logistik adalah …", "Maximum likelihood", ["maximumlikelihood", "likelihood", "mle"]),
                  cek_teks("Uji yang dipakai untuk asumsi homogenitas matriks kovarians adalah …", "Box's M", ["box"]),
                  cek_teks("Prosedur seleksi yang memungkinkan variabel keluar lagi setelah masuk disebut …", "Stepwise selection", ["stepwise"]),
                  cek_teks("Pendugaan kesalahan dengan menyisihkan satu objek, n kali, disebut …", "Validasi silang (leave-one-out)", ["leave", "validasisilang", "cross"]),
                  cek_teks("Ukuran korelasi skor diskriminan dengan keanggotaan kelompok adalah …", "Korelasi kanonik", ["kanonik", "canonical"]),
                  cek_teks("Analisis korespondensi menganalisis hubungan dua variabel berskala …", "Kategorik (nominal atau ordinal)", ["nominal", "kategorik", "ordinal"]),
                  cek_teks("Ukuran jarak antar profil pada analisis korespondensi adalah …", "Jarak chi-square", ["chi", "χ"]),
                  cek_teks("Nama lain plot korespondensi adalah …", "Perceptual map", ["perceptual", "peta"]),
                  cek_angka("Tabel kontingensi 5 × 3. Banyak dimensi maksimum?", 2, "min(4, 2) = 2."),
                  cek_teks("Matriks berisi semua tabel silang dua arah pada MCA disebut …", "Matriks Burt", ["burt"]),
                  cek_teks("Kolom output yang menunjukkan kualitas representasi titik adalah …", "Of Dimension to Inertia of Point (Total)", ["ofdimensiontoinertiaofpoint", "dimensiontoinertia", "total"]))),
})

Sd = S
SV = Sd["var"]
s_eq = [[SV[j], s3(Sd["eq"][j][0]), n(Sd["eq"][j][1], 3), "1", str(Sd["N"] - 2), sg(Sd["eq"][j][2])] for j in range(3)]
cm = Sd["cm"]
zb = Sd["Zbaru"]
klas_baru = "Lolos" if zb > Sd["cut"] else "Gagal"
b8.append({
    "id": "sim-b", "judul": "Simulasi paket B, output diskriminan (soal 16–30)", "meta": "Kasus latihan batch produk lolos atau gagal uji mutu",
    "kenapa": f"""<p>Sebuah pabrik ingin membedakan batch produk yang lolos dan gagal uji mutu berdasarkan suhu oven, kadar air, dan waktu tekan.
    Data {Sd['N']} batch ({Sd['n'][0]} lolos, {Sd['n'][1]} gagal). Baca output di bawah, lalu jawab soalnya. Kelompok 1 = Lolos, 2 = Gagal.</p>""",
    "blok": T(
        spss("Tests of Equality of Group Means", [["Variabel", "Wilks' Lambda", "F", "df1", "df2", "Sig."]], s_eq),
        spss("Test Results", [["", "", "Nilai"]], [[{"v": "Box's M", "c": 2}, s3(Sd["boxM"])], [{"v": "F", "r": 4}, "Approx.", s3(Sd["boxF"])], ["df1", str(int(Sd["bdf1"]))], ["df2", n(Sd["bdf2"], 3)], ["Sig.", s3(Sd["boxsig"])]], lab=2),
        spss("Eigenvalues", [["Function", "Eigenvalue", "% of Variance", "Cumulative %", "Canonical Correlation"]], [["1", "■■■", "100,0", "100,0", s3(Sd["rc"])]]),
        spss("Wilks' Lambda", [["Test of Function(s)", "Wilks' Lambda", "Chi-square", "df", "Sig."]], [["1", "■■■", n(Sd["chi"], 3), "3", sg(Sd["chisig"])]]),
        spss("Structure Matrix", [["Variabel", "Function 1"]], sorted([[SV[j], s3(Sd["struct"][j])] for j in range(3)], key=lambda r: -abs(float(r[1].replace(",", ".").replace("−", "-"))))),
        spss("Canonical Discriminant Function Coefficients", [["Variabel", "Function 1"]], [[SV[j], n(Sd["unstd"][j], 3)] for j in range(3)] + [["(Constant)", n(Sd["const"], 3)]]),
        spss("Functions at Group Centroids", [["Kelompok", "Function 1"]], [["Lolos", s3(Sd["cent"][0])], ["Gagal", s3(Sd["cent"][1])]]),
        spss("Classification Results (Original)", [["Aktual", "Lolos", "Gagal", "Total"]], [["Lolos", str(cm[0][0]), str(cm[0][1]), str(Sd["n"][0])], ["Gagal", str(cm[1][0]), str(cm[1][1]), str(Sd["n"][1])]]),
        sim("Paket B", 16,
            cek_teks("Variabel mana yang tidak berbeda signifikan antar kelompok pada α = 5%?", "X₃ waktu tekan", ["x3", "waktu"], f"Sig. X₃ = {sg(Sd['eq'][2][2])} > 0,05."),
            cek_teks("Variabel pembeda univariat terkuat adalah …", "X₂ kadar air" if Sd["eq"][1][0] < Sd["eq"][0][0] else "X₁ suhu oven",
                     ["x2", "kadar"] if Sd["eq"][1][0] < Sd["eq"][0][0] else ["x1", "suhu"], "Λ terkecil, F terbesar."),
            cek_teks("Apakah asumsi homogenitas kovarians terpenuhi? (ya/tidak)", "Ya", ["ya", "terpenuhi", "homogen"], f"Sig. Box's M = {s3(Sd['boxsig'])} > 0,05, H₀ gagal ditolak."),
            cek_angka("Berapa F tabel uji kesamaan rata-rata, F(0,05; 1; 58)?", Sd["Ftab"], f"F(0,05; 1; 58) = {n(Sd['Ftab'], 3)}.", 0.01),
            cek_angka("Korelasi kanonik tercetak. Berapa eigenvalue yang dihapus?", Sd["eig"], f"r_c²/(1 − r_c²) = {n(Sd['rc']**2,3)}/{n(1-Sd['rc']**2,3)} = {n(Sd['eig'],3)}.", 0.005),
            cek_angka("Berapa Wilks' Lambda yang dihapus?", Sd["wilks"], f"1/(1 + {n(Sd['eig'],3)}) = {n(Sd['wilks'],3)}, atau 1 − r_c².", 0.003),
            cek_angka("Berapa df uji Wilks' Lambda?", 3, "p(g − 1) = 3 × 1 = 3.", 0),
            cek_angka("Berapa χ²(0,05; df) pembanding uji Wilks?", Sd["chitab"], "χ²(0,05; 3) = 7,815.", 0.01),
            cek_angka("Berapa persen variasi skor diskriminan yang dijelaskan perbedaan kelompok?", Sd["rc"] ** 2 * 100, f"r_c² = {n(Sd['rc']**2*100,1)}%.", 0.2, "%"),
            cek_teks("Berdasarkan structure matrix, makin tinggi kadar air, batch cenderung ke kelompok …", "Gagal", ["gagal"],
                     "Korelasi struktur kadar air bertanda negatif dan centroid Gagal negatif, jadi searah ke Gagal."),
            cek_angka("Berapa cutting score dengan prior sama?", Sd["cut"], f"({n(Sd['cent'][0],3)} + ({n(Sd['cent'][1],3)}))/2 = {n(Sd['cut'],3)}.", 0.003),
            cek_angka(f"Batch baru, suhu {n(Sd['baru'][0],1)}, kadar air {n(Sd['baru'][1],1)}, waktu tekan {n(Sd['baru'][2],1)}. Berapa skor Z?", zb, f"Substitusi ke fungsi, Z = {n(zb,3)}.", 0.02),
            cek_teks("Batch baru itu masuk kelompok …", klas_baru, [klas_baru.lower()], f"Centroid Lolos lebih besar, Z = {n(zb,3)} {'>' if zb > Sd['cut'] else '<'} {n(Sd['cut'],3)}."),
            cek_angka("Berapa akurasi klasifikasi (%)?", Sd["benar"] / Sd["N"] * 100, f"({cm[0][0]} + {cm[1][1]})/{Sd['N']} = {n(Sd['benar']/Sd['N']*100,1)}%.", 0.1, "%"),
            cek_angka("Berapa Press's Q?", Sd["Q"], f"[{Sd['N']} − {Sd['benar']}(2)]²/{Sd['N']} = {n(Sd['Q'],2)}, lebih dari 3,841.", 0.05)),
    )})

CO = C["O"]
cpr = C["prop"]
cdek = {C["baris"][i]: C["kolom"][min(range(4), key=lambda j: C["jarak"][i][j])] for i in range(3)}
b8.append({
    "id": "sim-c", "judul": "Simulasi paket C, output korespondensi (soal 31–45)", "meta": "Kasus latihan shift produksi dan jenis cacat",
    "kenapa": f"""<p>Bagian mutu mencatat {int(C['n'])} produk cacat menurut shift produksi dan jenis cacat. Baca output, lalu jawab.</p>""",
    "blok": T(
        spss("Correspondence Table", [["Shift", *C["kolom"], "Active Margin"]], [[C["baris"][i], *[str(int(x)) for x in CO[i]], str(int(C["rt"][i]))] for i in range(3)] + [["Active Margin", *[str(int(x)) for x in C["ct"]], str(int(C["n"]))]]),
        spss("Chi-Square Tests", [["", "Value", "df", "Asymp. Sig."]], [["Pearson Chi-Square", n(C["chi"], 3), "■", sg(C["sig"])]]),
        spss("Summary", [["Dimension", "Singular Value", "Inertia", "Proportion of Inertia"]], [[str(k + 1), s3(C["sv"][k]), "■■■" if k == 0 else s3(C["inr"][k]), s3(cpr[k])] for k in range(2)] + [["Total", "", s3(C["tot"]), "1,000"]]),
        spss("Overview Row Points (skor)", [["Shift", "Mass", "Dim 1", "Dim 2", "Ctr Dim 1"]], [[C["baris"][i], s3(C["r"][i]), s3(C["scR"][i][0]), s3(C["scR"][i][1]), s3(C["ctR"][i][0])] for i in range(3)]),
        spss("Overview Column Points (skor)", [["Cacat", "Mass", "Dim 1", "Dim 2", "Ctr Dim 1"]], [[C["kolom"][j], s3(C["c"][j]), s3(C["scC"][j][0]), s3(C["scC"][j][1]), s3(C["ctC"][j][0])] for j in range(4)]),
        sim("Paket C", 31,
            cek_angka("Berapa df uji χ²?", 6, "(3 − 1)(4 − 1) = 6.", 0),
            cek_angka("Berapa χ² tabel pada α = 5%?", C["chitab"], "χ²(0,05; 6) = 12,592.", 0.01),
            cek_teks("Apakah shift dan jenis cacat berhubungan? (ya/tidak)", "Ya", ["ya", "berhubungan"], f"χ² = {n(C['chi'],3)} > 12,592, H₀ ditolak."),
            cek_angka("Berapa frekuensi harapan sel Pagi–Retak?", C["E"][0][0], f"{int(C['rt'][0])} × {int(C['ct'][0])}/{int(C['n'])} = {n(C['E'][0][0],2)}.", 0.02),
            cek_angka("Berapa sumbangan χ² sel Pagi–Retak?", C["cellchi"][0][0], f"(42 − {n(C['E'][0][0],2)})²/{n(C['E'][0][0],2)} = {n(C['cellchi'][0][0],3)}.", 0.02),
            cek_angka("Berapa inersia total?", C["tot"], f"χ²/n = {n(C['chi'],3)}/{int(C['n'])} = {n(C['tot'],3)}.", 0.002),
            cek_angka("Berapa inersia dimensi 1 yang dihapus?", C["inr"][0], f"Singular value² = {n(C['sv'][0],3)}² = {n(C['inr'][0],3)}.", 0.002),
            cek_angka("Berapa dimensi maksimum tabel ini?", 2, "min(2, 3) = 2.", 0),
            cek_angka("Berapa persen keragaman dijelaskan dimensi 1?", cpr[0] * 100, f"{n(cpr[0]*100,1)}%.", 0.2, "%"),
            cek_angka("Berapa profil baris sel Malam–Gores?", CO[2][1] / C["rt"][2], f"40/{int(C['rt'][2])} = {n(CO[2][1]/C['rt'][2],3)}.", 0.002),
            cek_angka("Berapa profil kolom sel Pagi–Warna?", CO[0][3] / C["ct"][3], f"28/{int(C['ct'][3])} = {n(CO[0][3]/C['ct'][3],3)}.", 0.002),
            cek_angka("Batas kontribusi titik kolom yang dianggap besar?", 0.25, "1/J = 1/4 = 0,250.", 0.001),
            cek_angka("Berapa jarak Euclidean Malam ke Penyok?", C["jarak"][2][2], f"Dari skor kedua titik, d = {n(C['jarak'][2][2],3)}.", 0.003),
            cek_teks("Jenis cacat terdekat dengan shift Pagi adalah …", cdek["Pagi"], [cdek["Pagi"].lower()], "Hitung jarak Pagi ke keempat cacat, ambil terkecil."),
            cek_teks("Shift yang paling berasosiasi dengan cacat gores dan penyok adalah …", "Malam", ["malam"], "Malam berada di sisi negatif dimensi 1 bersama gores dan penyok."))),
})

# =====================================================================
# BABAK 9 PENUTUP
# =====================================================================
b9 = []
b9.append({
    "id": "kilat", "judul": "Jalur kilat", "meta": "Urutan kerja di lembar jawaban dan kesalahan paling sering",
    "kenapa": f"<p>Kalau waktu tinggal sedikit, {mk('cukup halaman ini')}. Urutannya mengikuti urutan tabel output.</p>",
    "blok": T(
        tabel(["Soal meminta", "Ambil dari", "Tulis"], [
            ["Variabel berbeda antar kelompok", "Tests of Equality of Group Means", "Uji F per variabel, Sig. < α berarti berbeda"],
            ["Asumsi homogenitas", "Box's M", "Sig. > α, homogen"], ["Multikolinearitas", "Pooled within correlation, tolerance, VIF", "r < 0,80, tol > 0,10, VIF < 10"],
            ["Fungsi signifikan", "Wilks' Lambda", "χ² = −(N − 1 − (p + g)/2) ln Λ, df = p(g − 1)"], ["Kekuatan fungsi", "Eigenvalues", "r_c² = λ/(1 + λ)"],
            ["Variabel terpenting", "Structure matrix", "|korelasi struktur| terbesar, ≥ 0,30 berarti"], ["Objek baru", "Koefisien tak terstandardisasi dan centroid", "Z lalu bandingkan Z_cut"],
            ["Ketepatan", "Classification results", "Akurasi, APER, Press's Q, 1,25 C_pro"], ["Hubungan dua kategorik", "Crosstabs", "Uji χ², df = (I − 1)(J − 1), E ≥ 5"],
            ["Profil", "Row/Column profiles", "Bandingkan dengan Mass"], ["Persen keragaman", "Summary", "Kumulatif dua dimensi, ≥ 70–80%"],
            ["Arti dimensi", "Of Point to Inertia of Dimension", "Kontribusi > 1/I atau 1/J"], ["Ketepatan titik", "Of Dimension to Inertia of Point", "Total mendekati 1"],
            ["Kedekatan", "Score in Dimension", "Jarak Euclidean, terkecil = terdekat"]], kiri=[1, 2]),
        tabel(["Angka kunci UMKM", "Nilai"], [["Λ, χ², Sig.", "0,403, 78,164, 0,000"], ["Eigenvalue, r_c", "1,482, 0,773"], ["Box's M Sig.", "0,852"], ["Centroid", "1,077 dan −1,346"],
                                              ["Z_cut", "−0,135"], ["Akurasi, Press's Q", "85,6%, 45,51"]], kiri=[1]),
        tabel(["Angka kunci e-commerce", "Nilai"], [["χ², df, Sig.", "135,620, 12, 0,000"], ["Inersia total", "0,212"], ["Dimensi 1, 2, kumulatif", "75,2%, 24,5%, 99,7%"],
                                                    ["Pasangan terdekat", "25–34 e-wallet, 35–44 kartu kredit, ≥ 45 COD"]], kiri=[1]),
        jebak("Λ kecil itu bagus, Sig. Box's M yang besar itu bagus.", "Koefisien standar untuk tafsiran, koefisien tak terstandardisasi untuk menghitung Z.", "ln bukan log.",
              "Singular value dikuadratkan dulu jadi inersia.", "Jarak terdekat dihitung, bukan ditebak dari plot.", "Profil baris dibagi total baris, bukan n."),
    )})

CS = [
    ("1. Memilih metode", [["Dipakai ketika", "Soal bertanya teknik apa yang cocok"], ["Tujuan", "Mencocokkan jenis data dengan teknik"],
                           ["Aturan", "Y kategorik dan X metrik → diskriminan. Ada X kategorik atau asumsi dilanggar → regresi logistik. Dua variabel kategorik tanpa Y → korespondensi. Tiga kategorik atau lebih → MCA"],
                           ["Kata kunci", "Diskriminan dependensi, korespondensi interdependensi"]]),
    ("2. Uji beda rata-rata tiap variabel", [["Dipakai ketika", "Tabel Tests of Equality of Group Means"], ["Tujuan", "Melihat variabel mana yang membedakan kelompok secara univariat"],
                                            ["Rumus", "F ~ F(g − 1, N − g), Λⱼ = 1/(1 + F(g − 1)/(N − g))"], ["Keputusan", "Tolak H₀ (μ sama) jika Sig. < α atau F > F tabel. Terkuat = Λ terkecil"]]),
    ("3. Uji asumsi kovarians homogen", [["Dipakai ketika", "Tabel Log Determinants dan Test Results (Box's M)"], ["Tujuan", "Memastikan fungsi linear sah"],
                                         ["Rumus", "H₀: Σ₁ = Σ₂ = … = Σg, df1 = (g − 1)p(p + 1)/2"], ["Keputusan", "Sig. > α, H₀ gagal ditolak, homogen (yang diharapkan)"]]),
    ("4. Uji signifikansi fungsi", [["Dipakai ketika", "Tabel Eigenvalues dan Wilks' Lambda"], ["Tujuan", "Memastikan fungsi diskriminan bermakna"],
                                    ["Rumus", "Λ = 1/(1 + λ), r_c = √(λ/(1 + λ)), χ² = −(N − 1 − (p + g)/2) ln Λ, df = p(g − 1), λ = r_c²/(1 − r_c²)"],
                                    ["Keputusan", "H₀ ditolak jika Sig. < α atau χ² > χ²(α; df). Λ mendekati 0 pemisahan baik"]]),
    ("5. Variabel pembeda terkuat", [["Dipakai ketika", "Standardized coefficients dan Structure Matrix"], ["Tujuan", "Memberi arti fungsi"],
                                     ["Aturan", "|korelasi struktur| terbesar terkuat, ≥ 0,30 berarti. Tanda dibaca bersama tanda centroid"], ["Catatan", "Koefisien mentah tidak dipakai untuk membandingkan"]]),
    ("6. Klasifikasi objek baru", [["Dipakai ketika", "Canonical Discriminant Function Coefficients, Group Centroids, Classification Function Coefficients"],
                                   ["Tujuan", "Menentukan kelompok objek baru"], ["Rumus", "Z = a₀ + Σaⱼxⱼ. Z_cut = (Z̄₁ + Z̄₂)/2 (prior sama) atau (n₁Z̄₂ + n₂Z̄₁)/N (berbobot). Fungsi klasifikasi, pilih C terbesar"],
                                   ["Keputusan", "Jika Z̄₁ > Z̄₂, Z > Z_cut masuk kelompok 1"]]),
    ("7. Ketepatan klasifikasi", [["Dipakai ketika", "Classification Results atau confusion matrix"], ["Tujuan", "Menilai kebaikan model dibanding tebakan acak"],
                                  ["Rumus", "Akurasi = diagonal/N, APER = 1 − akurasi, Q = [N − n_c K]²/(N(K − 1)), C_pro = Σp², C_max = n terbesar/N"],
                                  ["Keputusan", "Q > χ²(α; 1) (3,841 atau 6,635), akurasi > 1,25 C_pro, cross-validated dekat original"]]),
    ("8. Uji independensi", [["Dipakai ketika", "Correspondence table, Expected count, Chi-Square Tests"], ["Tujuan", "Memastikan dua variabel kategorik berhubungan sebelum plot ditafsirkan"],
                             ["Rumus", "E = n_i· n_·j/n, χ² = Σ(O − E)²/E, df = (I − 1)(J − 1), V = √(χ²/(n min(I − 1, J − 1)))"],
                             ["Keputusan", "Tolak H₀ (saling bebas) jika Sig. < α atau χ² > χ² tabel. Syarat ≤ 20% sel E < 5, tidak ada E < 1"]]),
    ("9. Profil dan massa", [["Dipakai ketika", "Row Profiles, Column Profiles"], ["Tujuan", "Membandingkan komposisi kategori yang ukurannya berbeda"],
                             ["Rumus", "Profil baris = n_ij/n_i·, profil kolom = n_ij/n_·j, massa = total/n"], ["Aturan", "Profil di atas Mass berarti kecenderungan khas kategori itu"]]),
    ("10. Kebaikan plot", [["Dipakai ketika", "Summary dan Overview Points"], ["Tujuan", "Menilai plot dan arti dimensi"],
                           ["Rumus", "Inertia = sv², total = χ²/n, proporsi = inertia/total, K maks = min(I − 1, J − 1)"],
                           ["Aturan", "Kumulatif ≥ 70–80% baik. Kontribusi > 1/I atau 1/J membentuk dimensi. Kualitas mendekati 1 akurat, < 0,5 hati-hati"]]),
    ("11. Kedekatan kategori", [["Dipakai ketika", "Score in Dimension dan biplot"], ["Tujuan", "Menentukan pasangan baris dan kolom yang berasosiasi"],
                                ["Rumus", "d = √((x₁ − y₁)² + (x₂ − y₂)²). Jarak chi-square antar profil = √(Σ(selisih profil)²/c_j)"],
                                ["Aturan", "Jarak terkecil terdekat. Searah dari pusat berasosiasi, berseberangan jarang bersama"]]),
    ("12. Template uji hipotesis", [["Urutan", "Hipotesis (H₀ dan H₁ dengan notasi dan arti) → Tingkat signifikansi → Statistik uji (nilai dari output) → Daerah penolakan (nilai tabel atau Sig. < α) → Keputusan → Kesimpulan dalam konteks soal"],
                                    ["Uji F", "Equality of Group Means, Box's M"], ["Uji χ²", "Wilks (Bartlett), independensi, Press's Q (df = 1)"],
                                    ["Kalimat kesimpulan", "Sebut variabel dan kelompok asli, tidak berhenti di \"H₀ ditolak\""]]),
]
b9.append({
    "id": "cheat", "judul": "Cheat sheet per kegunaan", "meta": "Dua belas kartu, masing-masing dipakai kapan, tujuannya, rumus, keputusan", "cetak": True,
    "kenapa": "<p>Kartu disusun menurut situasi soal, bukan menurut bab. Saat membaca soal, cari kartu yang kolom \"Dipakai ketika\"-nya cocok, lalu ikuti rumus dan keputusannya.</p>",
    "blok": [uji(b, j) for j, b in CS],
})

chi = H["tab_chi"]
Ft = H["tab_F"]
b9.append({
    "id": "tabel-uji", "judul": "Tabel χ² dan F", "meta": "Siap cetak A5, dua halaman", "cetak": True,
    "kenapa": "<p>Nilai kritis dari scipy. Halaman pertama χ² (luas ekor kanan α), halaman kedua F dengan α = 0,05. "
    "Untuk df2 di antara dua baris (misalnya 88), pakai baris terdekat yang lebih kecil (80) supaya keputusan tetap aman, atau interpolasi. Sebagai contoh F(0,05; 1; 88) = 3,949.</p>",
    "blok": T(
        tabel(["df", "α = 0,10", "α = 0,05", "α = 0,01"], [[str(r[0]), n(r[1], 3), n(r[2], 3), n(r[3], 3)] for r in chi], judul="Tabel χ²(α; df)", sorot=[0, 3, 11]),
        teks('<div class="pisah-hal"></div>'),
        tabel(["df2 \\ df1", *[str(i) for i in range(1, 11)]], [["∞" if r[0] > 10 ** 6 else str(r[0]), *[n(x, 2) for x in r[1:]]] for r in Ft], judul="Tabel F(0,05; df1; df2)"),
    )})

# =====================================================================
# LAMPIRAN MATRIKS
# =====================================================================
MT = U["mat"]
Sp, inv = MT["Sp"], MT["inv"]


def f(x, k=3): return n(x, k).replace(",", "{,}").replace("−", "-")


lamp = [{
    "id": "lamp-fisher", "judul": "Fisher dua variabel dengan matriks 2×2", "meta": "Lampiran, di luar inti ujian. Memakai X₁ omzet dan X₂ lama usaha kasus UMKM",
    "kenapa": f"""<p>PPT menulis rumus Fisher untuk dua populasi, a = S<sub>p</sub>⁻¹(x̄₁ − x̄₂), dengan objek masuk kelompok 1 jika aᵀx ≥ m. Kalau soal memintanya,
    {mk('pasti dibatasi dua variabel')} karena matriks 4 × 4 tidak masuk akal dihitung dengan tangan.</p>""",
    "blok": T(
        rumus(L(r"s^2_{p,j}=\frac{(n_1-1)s_{1j}^2+(n_2-1)s_{2j}^2}{n_1+n_2-2},\qquad s_{p,12}=r_{12}\sqrt{s^2_{p,1}s^2_{p,2}}"), None, "Langkah 1, kovarians gabungan"),
        rumus(L(r"\mathbf S_p=\begin{bmatrix}«a»&«b»\\«b»&«c»\end{bmatrix}", a=f(Sp[0][0], 2), b=f(Sp[0][1], 2), c=f(Sp[1][1], 3)), None,
              "Hasil, dari SD tiap kelompok dan korelasi pooled 0,195"),
        rumus(L(r"\mathbf S_p^{-1}=\frac{1}{ad-b^2}\begin{bmatrix}d&-b\\-b&a\end{bmatrix},\quad \det=«d»,\quad \mathbf S_p^{-1}=\begin{bmatrix}«i11»&«i12»\\«i12»&«i22»\end{bmatrix}",
                d=f(MT["det"], 2), i11=f(inv[0][0], 5), i12=f(inv[0][1], 5), i22=f(inv[1][1], 5)), None, "Langkah 2, invers 2×2"),
        rumus(L(r"\mathbf a=\mathbf S_p^{-1}(\bar{\mathbf x}_1-\bar{\mathbf x}_2)=\mathbf S_p^{-1}\begin{bmatrix}«d1»\\«d2»\end{bmatrix}=\begin{bmatrix}«a1»\\«a2»\end{bmatrix}",
                d1=f(MT["d"][0]), d2=f(MT["d"][1]), a1=f(MT["a"][0], 4), a2=f(MT["a"][1], 4)), None, "Langkah 3, koefisien"),
        rumus(L(r"m=\tfrac12\,\mathbf a^T(\bar{\mathbf x}_1+\bar{\mathbf x}_2)=\tfrac12\left[«a1»(«s1»)+«a2»(«s2»)\right]=«m»",
                a1=f(MT["a"][0], 4), a2=f(MT["a"][1], 4), s1=f(MT["msum"][0]), s2=f(MT["msum"][1]), m=f(MT["m"])), None, "Langkah 4, titik potong"),
        kertas(f"UMKM A (X₁ = 78, X₂ = 10), y = {n(MT['a'][0],4)}(78) + {n(MT['a'][1],4)}(10) = {n(MT['yA'],3)} ≥ m = {n(MT['m'],3)}, masuk Lancar.<br>"
               f"UMKM B (X₁ = 60, X₂ = 5), y = {n(MT['yB'],3)} < {n(MT['m'],3)}, masuk Macet.", "Langkah 5, klasifikasi"),
        kalk([kk([["(49×16.497²+39×19.154²)÷88"], "=", "SHIFT", "RCL", "(−)"], "s²p,1 simpan ke A.", n(Sp[0][0], 2).replace(",", ".")),
              kk([["(49×2.783²+39×2.659²)÷88"], "=", "SHIFT", "RCL", "°'\""], "s²p,2 simpan ke B.", n(Sp[1][1], 3).replace(",", ".")),
              kk([["0.195√(AB)"], "=", "SHIFT", "RCL", "hyp"], "Kovarians simpan ke C.", n(Sp[0][1], 3).replace(",", ".")),
              kk([["(B×19.745−C×3.435)÷(AB−C²)"], "="], "Koefisien a₁.", n(MT["a"][0], 4).replace(",", ".")),
              kk([["(A×3.435−C×19.745)÷(AB−C²)"], "="], "Koefisien a₂.", n(MT["a"][1], 4).replace(",", "."))], "Seluruh hitungan dengan memori", cat=STO),
        jebak("Selisih rata-rata x̄₁ − x̄₂ ditulis kelompok 1 dikurangi kelompok 2, supaya aturan \"masuk kelompok 1 jika y ≥ m\" berlaku.",
              "Hasil a di sini berbeda skala dengan koefisien SPSS, tetapi arah keputusan klasifikasinya sama."),
    )}]

KONTEN = {
    "kode": "multivar-eas26", "merek": "EAS Multivariat",
    "babak": [
        {"judul": "Mulai di sini", "nomor": "", "langkah": peta},
        {"judul": "1 · Konsep diskriminan", "nomor": "1", "langkah": b1},
        {"judul": "2 · Output diskriminan UMKM", "nomor": "2", "langkah": b2},
        {"judul": "3 · Hitung diskriminan", "nomor": "3", "langkah": b3},
        {"judul": "4 · Konsep korespondensi", "nomor": "4", "langkah": b4},
        {"judul": "5 · Output korespondensi e-commerce", "nomor": "5", "langkah": b5},
        {"judul": "6 · Hitung korespondensi", "nomor": "6", "langkah": b6},
        {"judul": "7 · Bedah EAS 2025", "nomor": "7", "langkah": b7},
        {"judul": "8 · Simulasi 45 soal", "nomor": "8", "langkah": b8},
        {"judul": "9 · Penutup dan bahan cetak", "nomor": "9", "langkah": b9},
        {"judul": "Lampiran matriks", "nomor": "L", "langkah": lamp},
    ],
}
js = "window.KONTEN = " + json.dumps(KONTEN, ensure_ascii=False) + ";\n"
open("../konten.js", "w").write(js)
print("konten.js", len(js) // 1024, "KB,", sum(len(b["langkah"]) for b in KONTEN["babak"]), "langkah,",
      sum(len(x["soal"]) for b in b8 for x in b["blok"] if x.get("t") == "sim"), "soal simulasi")
print("baru", Sd["baru"], round(zb, 3), round(Sd["cut"], 3), klas_baru, "dekat", cdek)
