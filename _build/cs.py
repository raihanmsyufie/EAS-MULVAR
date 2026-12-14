"""Cheat sheet per kegunaan (kalibrasi 15 Desember 2026).
Tiap kartu: flag Krusial/Opsional, Dipakai ketika, Tujuan, rumus LaTeX lengkap dengan notasi dan kegunaan,
contoh soal dengan pembahasan LaTeX. Angka contoh dari PPT W14 dan W15."""
from alat import *


def flag(k): return '<span class="flag kr">Krusial</span>' if k else '<span class="flag op">Opsional</span>'


def kepala(judul, krusial, kapan, tujuan, catatan=None):
    h = f'<p class="tengah">{flag(krusial)}</p><table class="t kiri-t"><tr><th>Dipakai ketika</th><td>{kapan}</td></tr><tr><th>Tujuan</th><td>{tujuan}</td></tr>'
    if catatan: h += f"<tr><th>Catatan</th><td>{catatan}</td></tr>"
    return kartu(judul, h + "</table>", "cs")


def contoh(soal, bahas, judul="Contoh soal"):
    return kertas(f"<p><b>Soal.</b> {soal}</p><p><b>Pembahasan.</b></p>{bahas}", judul)


def D(tex): return r"\[" + tex + r"\]"


def I(tex): return r"\(" + tex + r"\)"


# =====================================================================
cs1 = {"id": "cs-dis-konsep", "judul": "Cheat sheet A, diskriminan, memilih metode dan konsep", "cetak": True,
       "meta": "Memilih metode, banyak fungsi, ide Fisher, asumsi, tolerance dan VIF",
       "kenapa": "<p>Setiap kartu memuat flag, situasi soal, tujuan, rumus lengkap dengan arti notasinya, dan contoh soal yang dibahas penuh. Kartu Krusial wajib masuk A5, kartu Opsional dipilih kalau masih ada ruang.</p>",
       "blok": T(
           kepala("A1. Memilih metode", True, "Soal bertanya teknik apa yang cocok untuk suatu data", "Mencocokkan jenis data dengan teknik"),
           tabel(["Jenis data", "Teknik"], [["Y kategorik, semua X metrik, asumsi normal dan homogen terpenuhi", "Analisis diskriminan"],
                                            ["Y kategorik, ada X kategorik atau asumsi dilanggar", "Regresi logistik"],
                                            ["Dua variabel kategorik, tidak ada Y", "Analisis korespondensi"],
                                            ["Tiga variabel kategorik atau lebih", "Multiple correspondence analysis (MCA)"]], kiri=[0, 1]),
           contoh("Peneliti ingin memprediksi pelanggan churn (ya/tidak) dari lama berlangganan (bulan), tagihan bulanan (rupiah), dan jenis kelamin. Metode yang tepat?",
                  "<p>Y kategorik, tetapi jenis kelamin adalah prediktor kategorik, jadi asumsi normal multivariat untuk X tidak mungkin terpenuhi. Metode yang tepat regresi logistik. "
                  "Kalau jenis kelamin dibuang dan dua prediktor metrik sisanya normal dengan kovarians homogen, analisis diskriminan boleh dipakai.</p>"),

           kepala("A2. Banyak fungsi diskriminan", True, "Soal bertanya berapa fungsi yang terbentuk, atau kenapa output hanya punya Function 1",
                  "Menentukan banyak dimensi pemisah kelompok"),
           rumus(r"K=\min(g-1,\;p)", [["K", "banyak fungsi diskriminan"], ["g", "banyak kelompok (kategori Y)"], ["p", "banyak variabel prediktor"]], "Dipakai untuk menghitung banyak fungsi"),
           teks(f"<p>Alasannya, {I('g')} titik centroid selalu muat di ruang berdimensi {I('g-1')} (dua titik cukup satu garis, tiga titik cukup satu bidang), dan dimensinya tidak bisa melebihi banyak variabel {I('p')}.</p>"),
           contoh("Tentukan banyak fungsi untuk (a) status kredit lancar/macet dengan 4 prediktor, (b) pemasok layak/bersyarat/tidak layak dengan 5 prediktor, (c) 4 segmen pelanggan dengan 2 prediktor.",
                  D(r"\begin{aligned}\text{(a)}\;&K=\min(2-1,4)=\min(1,4)=1\\ \text{(b)}\;&K=\min(3-1,5)=\min(2,5)=2\\ \text{(c)}\;&K=\min(4-1,2)=\min(3,2)=2\end{aligned}")
                  + "<p>Pada (c) yang membatasi adalah banyak prediktor, bukan banyak kelompok.</p>"),

           kepala("A3. Ide Fisher dan eigenvalue", False, "Soal konsep tentang cara koefisien diperoleh", "Menjelaskan asal koefisien dan eigenvalue"),
           rumus(r"\max_{\mathbf a}\;\frac{\mathbf a^{T}\mathbf B\,\mathbf a}{\mathbf a^{T}\mathbf W\,\mathbf a}\quad\Longrightarrow\quad \mathbf W^{-1}\mathbf B\,\mathbf a=\lambda\,\mathbf a",
                 [[r"\mathbf B", "matriks jumlah kuadrat dan hasil kali antar kelompok (between)"], [r"\mathbf W", "matriks jumlah kuadrat dan hasil kali dalam kelompok (within)"],
                  [r"\mathbf a", "vektor eigen, menjadi koefisien fungsi"], [r"\lambda", "eigenvalue, rasio variasi antar terhadap variasi dalam kelompok dari skor Z"]],
                 "Kriteria Fisher, dipakai untuk menjelaskan koefisien"),
           contoh("Eigenvalue kasus UMKM 1,482. Artikan.",
                  "<p>Variasi skor Z antar kelompok lancar dan macet 1,482 kali variasi skor Z di dalam kelompok. Fisher memilih bobot a yang membuat rata-rata kelompok sejauh mungkin dan variasi di dalam kelompok sekecil mungkin, dan rasio terbesarnya adalah "
                  + I(r"\lambda=1{,}482") + ".</p>"),

           kepala("A4. Asumsi dan multikolinearitas", True, "Soal meminta asumsi, atau output Pooled Within-Groups Correlation dan Tolerance",
                  "Memastikan fungsi linear sah dan koefisien stabil",
                  "Normal multivariat berlaku untuk X di dalam tiap kelompok (Y kategorik tidak mungkin normal). Ukuran kelompok terkecil harus lebih besar dari \\(p\\), total minimal 5 objek per prediktor, ideal 20."),
           tabel(["Asumsi", "Diperiksa lewat", "Terpenuhi bila"], [["Normal multivariat X tiap kelompok", "Q-Q plot jarak Mahalanobis", "Titik mengikuti garis"],
                                                                   ["Kovarians homogen", "Box's M", r"Sig. \(>\alpha\)"], ["Tanpa multikolinearitas", "Korelasi pooled, Tolerance, VIF", r"\(|r|<0,8\), \(\mathrm{Tol}>0,1\), \(\mathrm{VIF}<10\)"],
                                                                   ["Tanpa outlier", "Jarak Mahalanobis", "Tidak ada yang ekstrem"], ["Hubungan linear antar X", "Scatter plot", "Pola lurus"]], kiri=[0, 1, 2]),
           rumus(r"r_{jk}=\frac{s_{p,jk}}{\sqrt{s_{p,jj}\,s_{p,kk}}},\qquad \mathrm{Tol}_j=1-R_j^2,\qquad \mathrm{VIF}_j=\frac{1}{\mathrm{Tol}_j}=\frac{1}{1-R_j^2}",
                 [["r_{jk}", r"korelasi pooled within-groups antara \(X_j\) dan \(X_k\), dihitung di dalam kelompok lalu digabung"], ["s_{p,jk}", r"kovarians gabungan (pooled) \(X_j\) dan \(X_k\)"],
                  ["R_j^2", r"\(R^2\) regresi \(X_j\) terhadap semua prediktor lain"], [r"\mathrm{Tol}_j", r"bagian variasi \(X_j\) yang tidak dijelaskan prediktor lain"], [r"\mathrm{VIF}_j", "faktor pembengkakan varians koefisien"]],
                 "Dipakai untuk memeriksa multikolinearitas"),
           contoh("Tolerance X₁ omzet 0,796. Hitung R² dan VIF-nya, lalu artikan. Bagaimana jika hanya ada dua prediktor X₁ dan X₄ dengan korelasi 0,444?",
                  D(r"\begin{aligned}R_1^2&=1-\mathrm{Tol}_1=1-0,796=0,204\\ \mathrm{VIF}_1&=\frac{1}{0,796}=1,257\\[4pt] \text{dua prediktor: }R_1^2&=r_{14}^2=0,444^2=0,197\\ \mathrm{Tol}_1&=1-0,197=0,803,\qquad \mathrm{VIF}_1=\frac{1}{0,803}=1,246\end{aligned}")
                  + "<p>Sebanyak 20,4% variasi omzet dijelaskan prediktor lain. VIF 1,257 < 10, jadi tidak ada multikolinearitas. VIF di PCA tepat 1 karena komponennya dibuat saling tegak lurus, sedangkan di sini X adalah variabel asli sehingga wajar VIF sedikit di atas 1.</p>"),
           jebak("Z memang kombinasi linear dari X, jadi hubungan Z dengan X adalah definisi. Multikolinearitas hanya urusan antar X, karena koefisien dihitung lewat \\(\\mathbf W^{-1}\\) yang tidak stabil bila dua X hampir kembar.",
                 "Bartlett sphericity adalah uji PCA dan analisis faktor. Di diskriminan, Bartlett hanya muncul sebagai pendekatan χ² untuk Wilks."),
       )}

# =====================================================================
cs2 = {"id": "cs-dis-uji", "judul": "Cheat sheet B, diskriminan, tiga uji utama", "cetak": True,
       "meta": "Equality of Group Means, Box's M dan Log Determinants, Eigenvalues dan Wilks' Lambda",
       "kenapa": "<p>Tiga uji ini selalu muncul berurutan di output. Rantainya, eigenvalue besar membuat Λ kecil, χ² besar, dan H₀ ditolak.</p>",
       "blok": T(
           kepala("B1. Uji kesamaan rata-rata tiap variabel", True, "Tabel Tests of Equality of Group Means", "Melihat variabel mana yang membedakan kelompok secara univariat"),
           rumus(r"\Lambda_j=\frac{SS_{W,j}}{SS_{T,j}},\qquad F_j=\frac{SS_{B,j}/(g-1)}{SS_{W,j}/(N-g)},\qquad \Lambda_j=\frac{1}{1+F_j\,\frac{g-1}{N-g}}",
                 [[r"\Lambda_j", "Wilks' Lambda univariat variabel j, kecil berarti pembeda kuat"], ["SS_{W,j}, SS_{B,j}, SS_{T,j}", "jumlah kuadrat dalam, antar, dan total variabel j"],
                  ["F_j", r"statistik uji, berdistribusi \(F(g-1,\,N-g)\)"], ["N", "total objek"], ["g", "banyak kelompok"]], "Dipakai untuk uji univariat"),
           contoh("Output X₂ lama usaha menampilkan F = 35,206 dengan N = 90 dan g = 2, tetapi kolom Wilks' Lambda terhapus. Hitung Λ, F tabel, lalu putuskan.",
                  D(r"\begin{aligned}df_1&=g-1=1,\qquad df_2=N-g=88\\ \Lambda_2&=\frac{1}{1+35,206\cdot\frac{1}{88}}=\frac{1}{1,400}=0,714\\ F_{tabel}&=F(0,05;1;88)=3,949\\ F_{hitung}&=35,206>3,949\;\Rightarrow\;H_0\text{ ditolak}\end{aligned}")
                  + "<p>Rata-rata lama usaha debitur lancar dan macet berbeda signifikan. Variabel yang tidak signifikan di uji ini (X₄, Sig. 0,294) tetap boleh berada di dalam fungsi.</p>"),

           kepala("B2. Log determinant dan Box's M", True, "Tabel Log Determinants dan Test Results", "Menguji asumsi kovarians homogen, karena fungsi linear memakai satu kovarians gabungan",
                  r"Baris Lancar dan Macet adalah \(\ln|\mathbf S_k|\) tiap kelompok, baris pooled adalah \(\ln|\mathbf S_p|\) gabungan yang dipakai fungsi. Angka mirip berarti sebaran mirip."),
           rumus(r"M=(N-g)\ln|\mathbf S_p|-\sum_{k=1}^{g}(n_k-1)\ln|\mathbf S_k|,\qquad df_1=\frac{(g-1)\,p\,(p+1)}{2}",
                 [["M", "statistik Box's M, kecil berarti homogen"], [r"\mathbf S_p", "matriks varians-kovarians gabungan (pooled within-groups)"], [r"\mathbf S_k", "matriks varians-kovarians kelompok k"],
                  ["n_k", "ukuran kelompok k"], ["df_1", "derajat bebas pembilang pendekatan F"]], "Dipakai untuk menguji homogenitas kovarians"),
           contoh("Log determinant Lancar 15,067 (n = 50), Macet 14,693 (n = 40), pooled 14,968, dengan p = 4. Hitung M dan df₁.",
                  D(r"\begin{aligned}M&=88(14,968)-\left[49(15,067)+39(14,693)\right]\\ &=1317,18-\left[738,28+573,03\right]=5,87\approx5,840\\ df_1&=\frac{(2-1)(4)(5)}{2}=10\end{aligned}")
                  + "<p>Selisih kecil dari output karena log determinant dibulatkan 3 desimal. Output memberi F = 0,555 dan Sig. = 0,852 > 0,05, jadi H₀ gagal ditolak dan kovarians homogen.</p>"),

           kepala("B3. Eigenvalue, korelasi kanonik, Wilks' Lambda", True, "Tabel Eigenvalues dan Wilks' Lambda, termasuk kalau ada kolom yang dihapus",
                  "Menguji apakah fungsi diskriminan signifikan dan mengukur kekuatannya"),
           rumus(r"\Lambda=\prod_{k}\frac{1}{1+\lambda_k},\qquad r_c=\sqrt{\frac{\lambda}{1+\lambda}},\qquad \lambda=\frac{r_c^2}{1-r_c^2}",
                 [[r"\lambda_k", "eigenvalue fungsi ke-k"], [r"\Lambda", "Wilks' Lambda, perkalian untuk semua fungsi yang diuji"], ["r_c", "korelasi kanonik, keeratan skor Z dengan keanggotaan kelompok"],
                  ["r_c^2", r"proporsi variasi skor Z yang dijelaskan perbedaan kelompok, sama dengan \(1-\Lambda\) untuk satu fungsi"]], "Dipakai untuk melengkapi tabel Eigenvalues"),
           rumus(r"\chi^2=-\left[N-1-\frac{p+g}{2}\right]\ln\Lambda,\qquad df=p\,(g-1)",
                 [[r"\chi^2", "statistik uji Bartlett untuk Wilks"], [r"\ln", r"logaritma natural, bukan \(\log_{10}\)"], ["df", "derajat bebas"]], "Dipakai untuk menguji signifikansi fungsi"),
           contoh("Eigenvalue UMKM 1,482 dengan N = 90, p = 4, g = 2. Lengkapi Λ, r_c, r_c², χ², df, lalu putuskan.",
                  D(r"\begin{aligned}\Lambda&=\frac{1}{1+1,482}=0,403\\ r_c&=\sqrt{\frac{1,482}{2,482}}=\sqrt{0,597}=0,773,\qquad r_c^2=0,597\\ \chi^2&=-\left[90-1-\frac{4+2}{2}\right]\ln(0,403)=-86(-0,909)=78,16\\ df&=4(2-1)=4,\qquad \chi^2(0,05;4)=9,488\\ \chi^2_{hitung}&=78,16>9,488\;\Rightarrow\;H_0\text{ ditolak}\end{aligned}")
                  + "<p>Fungsi diskriminan signifikan, dan 59,7% variasi skor Z dijelaskan perbedaan status kredit.</p>"),
           contoh("Tiga kelompok dengan dua fungsi, eigenvalue 2,00 dan 0,25. Hitung Λ baris \"1 through 2\" dan baris \"2\".",
                  D(r"\begin{aligned}\Lambda_{1\text{–}2}&=\frac{1}{1+2,00}\cdot\frac{1}{1+0,25}=0,333\times0,800=0,267\\ \Lambda_{2}&=\frac{1}{1+0,25}=0,800\end{aligned}")
                  + "<p>Baris \"1 through 2\" menguji semua fungsi sekaligus, baris \"2\" menguji fungsi kedua setelah fungsi pertama dikeluarkan.</p>", "Contoh soal kedua"),
       )}

# =====================================================================
cs3 = {"id": "cs-dis-klas", "judul": "Cheat sheet C, diskriminan, variabel pembeda dan klasifikasi", "cetak": True,
       "meta": "Koefisien standar lawan structure matrix, skor Z, cutting score, fungsi klasifikasi, tiga kelompok atau lebih",
       "kenapa": "<p>Bagian ini paling sering jadi soal hitung. Koefisien tak terstandardisasi untuk menghitung Z, structure matrix untuk menafsirkan.</p>",
       "blok": T(
           kepala("C1. Koefisien terstandardisasi lawan structure matrix", True, "Tabel Standardized Coefficients dan Structure Matrix",
                  "Menentukan variabel pembeda terkuat dan arahnya",
                  "Tanda dibaca bersama centroid. Kalau centroid Lancar positif, korelasi positif mengarah ke Lancar."),
           rumus(r"a_j^{std}=a_j\,s_{p,j},\qquad r_j=\mathrm{corr}_{pooled}(X_j,\,Z)",
                 [["a_j", "koefisien tak terstandardisasi (dipakai menghitung Z)"], ["s_{p,j}", r"standar deviasi gabungan (pooled within) \(X_j\)"],
                  ["a_j^{std}", r"koefisien terstandardisasi, bobot unik \(X_j\) setelah X lain dikontrol"], ["r_j", r"korelasi struktur, korelasi sederhana \(X_j\) dengan Z, \(|r_j|\ge0,30\) berarti"]],
                 "Dipakai untuk menghubungkan dua koefisien dan membaca structure matrix"),
           contoh("Koefisien mentah X₃ rasio utang −0,067. Standar deviasi X₃ Lancar 10,997 (n = 50) dan Macet 11,307 (n = 40). Hitung koefisien terstandardisasinya.",
                  D(r"\begin{aligned}s_{p,3}^2&=\frac{49(10,997)^2+39(11,307)^2}{88}=\frac{5925,6+4986,2}{88}=124,0\\ s_{p,3}&=\sqrt{124,0}=11,14\\ a_3^{std}&=-0,067\times11,14=-0,746\approx-0,742\end{aligned}")
                  + "<p>Selisih kecil karena koefisien mentah dibulatkan 3 desimal.</p>"),
           contoh("Pada UMKM, X₄ tenaga kerja punya koefisien standar −0,174 tetapi korelasi struktur +0,092. Kenapa arahnya berbeda, dan bolehkah X₄ dibuang?",
                  "<p>Koefisien standar adalah sumbangan unik setelah X lain dikontrol, sedangkan korelasi struktur adalah korelasi sederhana. X₄ berkorelasi dengan X₁ omzet "
                  + I(r"(r=0,444)") + ". Setelah X₁ masuk, sisa sumbangan X₄ menjadi negatif. Ini efek supresi akibat korelasi antar X. "
                  "Untuk tafsiran dipakai korelasi struktur karena lebih stabil. Karena " + I(r"|0,092|<0,30") + " dan X₄ juga tidak signifikan di uji univariat (Sig. 0,294), X₄ layak dipertimbangkan dikeluarkan lewat stepwise atau dijalankan ulang. Tidak wajib, karena akurasi biasanya hampir sama.</p>", "Contoh soal kedua"),

           kepala("C2. Skor Z dan cutting score", True, "Diberi koefisien tak terstandardisasi dan centroid, diminta klasifikasi objek baru", "Menentukan kelompok objek baru (dua kelompok)"),
           rumus(r"Z=a_0+a_1X_1+a_2X_2+\cdots+a_pX_p", [["Z", "skor diskriminan objek"], ["a_0", "konstanta (Constant)"], ["a_j", "koefisien tak terstandardisasi"]], "Dipakai untuk menghitung skor objek"),
           rumus(r"Z_{cut}=\frac{\bar Z_1+\bar Z_2}{2}\;\;\text{(prior sama)},\qquad Z_{cut}=\frac{n_1\bar Z_2+n_2\bar Z_1}{n_1+n_2}\;\;\text{(berbobot)}",
                 [[r"\bar Z_k", "centroid kelompok k (Functions at Group Centroids)"], ["n_k", "ukuran kelompok k"]],
                 r"Dipakai untuk titik potong. Aturan, jika \(\bar Z_1>\bar Z_2\) maka \(Z>Z_{cut}\) masuk kelompok 1"),
           contoh("Fungsi UMKM " + I(r"Z=0,799+0,025X_1+0,188X_2-0,067X_3-0,045X_4") + ", centroid Lancar 1,077 dan Macet −1,346. Klasifikasikan UMKM A (78; 10; 48; 10) dan UMKM B (60; 5; 68; 12) dengan prior sama.",
                  D(r"\begin{aligned}Z_A&=0,799+0,025(78)+0,188(10)-0,067(48)-0,045(10)\\ &=0,799+1,950+1,880-3,216-0,450=0,963\\ Z_B&=0,799+0,025(60)+0,188(5)-0,067(68)-0,045(12)\\ &=0,799+1,500+0,940-4,556-0,540=-1,857\\ Z_{cut}&=\frac{1,077+(-1,346)}{2}=-0,135\end{aligned}")
                  + "<p>Centroid Lancar lebih besar. " + I(r"Z_A=0,963>-0,135") + " sehingga A masuk Lancar, " + I(r"Z_B=-1,857<-0,135") + " sehingga B masuk Macet.</p>"),
           contoh("Lancar n₁ = 80 dengan centroid 0,5 dan Macet n₂ = 20 dengan centroid −2,0. Hitung cutting score prior sama dan berbobot, lalu klasifikasikan objek dengan Z = −1,0.",
                  D(r"\begin{aligned}Z_{cut}^{sama}&=\frac{0,5+(-2,0)}{2}=-0,75\\ Z_{cut}^{bobot}&=\frac{80(-2,0)+20(0,5)}{80+20}=\frac{-160+10}{100}=-1,50\end{aligned}")
                  + "<p>Dengan prior sama, " + I(r"-1,0<-0,75") + " sehingga objek masuk Macet. Dengan berbobot, " + I(r"-1,0>-1,50") + " sehingga objek masuk Lancar. "
                  "Titik potong berbobot bergeser ke kelompok kecil, sehingga kelompok besar mendapat wilayah lebih luas. Rumus berbobot dipakai bila proporsi sampel mencerminkan populasi, misalnya bank tahu memang hanya 20% debitur yang macet. "
                  "Untuk UMKM versi berbobot memberi " + I(r"\frac{50(-1,346)+40(1,077)}{90}=-0,269") + ".</p>", "Contoh soal kedua (ukuran kelompok berbeda)"),

           kepala("C3. Fungsi klasifikasi Fisher dan tiga kelompok atau lebih", True, "Tabel Classification Function Coefficients, atau Y punya tiga kategori atau lebih",
                  "Mengklasifikasikan objek tanpa cutting score",
                  "Cutting score tunggal hanya berlaku untuk dua kelompok. Dengan prior sama dan semua fungsi dipakai, fungsi klasifikasi dan centroid terdekat selalu memberi hasil sama."),
           rumus(r"C_k(\mathbf x)=c_{k0}+c_{k1}X_1+\cdots+c_{kp}X_p,\qquad d_k=\sqrt{\sum_{m=1}^{K}(Z_m-\bar Z_{km})^2}",
                 [["C_k", "nilai fungsi klasifikasi kelompok k, objek masuk kelompok dengan C terbesar"], ["c_{k0}", "konstanta yang sudah memuat ln prior"],
                  ["d_k", "jarak Euclidean objek ke centroid kelompok k di ruang fungsi, objek masuk kelompok dengan d terkecil"], [r"\bar Z_{km}", "centroid kelompok k pada fungsi m"]],
                 "Dipakai untuk klasifikasi dua kelompok atau lebih"),
           contoh("Koefisien klasifikasi Lancar (0,236; 0,878; 0,353; 0,022; konstanta −22,698) dan Macet (0,176; 0,423; 0,514; 0,130; konstanta −24,959). Klasifikasikan UMKM A (78; 10; 48; 10).",
                  D(r"\begin{aligned}C_{L}&=-22,698+0,236(78)+0,878(10)+0,353(48)+0,022(10)=21,654\\ C_{M}&=-24,959+0,176(78)+0,423(10)+0,514(48)+0,130(10)=18,971\end{aligned}")
                  + "<p>" + I(r"C_L>C_M") + ", jadi UMKM A masuk Lancar, sama dengan hasil cutting score.</p>"),
           contoh("Tiga kelompok dengan dua fungsi. Centroid G1 (1,5; 0,2), G2 (−0,4; 0,9), G3 (−1,1; −1,0). Objek baru punya skor (Z₁; Z₂) = (0,3; 0,6). Masuk kelompok mana?",
                  D(r"\begin{aligned}d_1&=\sqrt{(0,3-1,5)^2+(0,6-0,2)^2}=\sqrt{1,44+0,16}=1,265\\ d_2&=\sqrt{(0,3+0,4)^2+(0,6-0,9)^2}=\sqrt{0,49+0,09}=0,762\\ d_3&=\sqrt{(0,3+1,1)^2+(0,6+1,0)^2}=\sqrt{1,96+2,56}=2,126\end{aligned}")
                  + "<p>Jarak terkecil ke G2, jadi objek masuk G2.</p>", "Contoh soal kedua (tiga kelompok)"),
       )}

# =====================================================================
cs4 = {"id": "cs-dis-tepat", "judul": "Cheat sheet D, diskriminan, ketepatan klasifikasi", "cetak": True,
       "meta": "Akurasi, APER, Press's Q, C_pro, C_max, validasi, seleksi variabel, kalau ada yang gagal",
       "kenapa": "<p>Hit ratio adalah nama lain akurasi. Press's Q memakai tebakan acak 1/K, sedangkan C_pro memakai proporsi ukuran kelompok.</p>",
       "blok": T(
           kepala("D1. Akurasi, APER, Press's Q, C_pro", True, "Tabel Classification Results atau confusion matrix", "Menilai apakah model lebih baik dari tebakan acak"),
           rumus(r"\text{Akurasi}=\frac{\sum_k n_{kk}}{N},\qquad \text{APER}=1-\text{Akurasi}=\frac{\text{sel di luar diagonal}}{N}",
                 [["n_{kk}", "objek kelompok k yang tepat diklasifikasi (diagonal)"], ["N", "total objek"]], "Dipakai untuk menghitung ketepatan dan kesalahan"),
           rumus(r"Q=\frac{\left[N-n_c\,K\right]^2}{N\,(K-1)}\sim\chi^2(1),\qquad C_{pro}=\sum_k p_k^2,\qquad C_{max}=\frac{n_{\text{terbesar}}}{N}",
                 [["n_c", "banyak objek yang tepat"], ["K", "banyak kelompok"], ["p_k", r"proporsi ukuran kelompok k, \(n_k/N\)"], ["C_{pro}", "proportional chance criterion"],
                  ["C_{max}", "maximum chance criterion, selalu menebak kelompok terbesar"]], "Dipakai untuk membandingkan dengan tebakan acak"),
           tabel(["Kriteria model baik", "Batas"], [["Akurasi", r"\(>1,25\,C_{pro}\) (minimal 25% di atas tebakan acak, Hair dkk.)"], ["Press's Q", r"\(>\chi^2(\alpha;1)\), yaitu 3,841 (\(\alpha=5\%\)) atau 6,635 (\(\alpha=1\%\))"],
                                                    ["Cross-validated", "Tidak jauh di bawah original"]], kiri=[1]),
           contoh("Classification Results UMKM, Lancar 43 tepat dan 7 salah (n = 50), Macet 6 salah dan 34 tepat (n = 40). Hitung akurasi, APER, Press's Q, C_pro, dan C_max, lalu nilai modelnya.",
                  D(r"\begin{aligned}\text{Akurasi}&=\frac{43+34}{90}=\frac{77}{90}=0,856,\qquad \text{APER}=\frac{7+6}{90}=0,144\\ Q&=\frac{[90-77(2)]^2}{90(2-1)}=\frac{(-64)^2}{90}=45,51\\ p_1&=\frac{50}{90}=0,556,\qquad p_2=\frac{40}{90}=0,444\\ C_{pro}&=0,556^2+0,444^2=0,309+0,198=0,506\\ 1,25\,C_{pro}&=0,633,\qquad C_{max}=\frac{50}{90}=0,556\end{aligned}")
                  + "<p>Akurasi 85,6% > 63,3% dan " + I(r"Q=45,51>\chi^2(0,01;1)=6,635") + ", jadi model jauh lebih baik dari tebakan acak.</p>"),
           contoh("EAS 2025 no 11, tiga kelompok kerentanan pangan dengan diagonal 23, 10, 28 dan ukuran 26, 16, 32 (N = 74). Hitung akurasi, APER, Press's Q, dan C_pro.",
                  D(r"\begin{aligned}\text{Akurasi}&=\frac{23+10+28}{74}=\frac{61}{74}=0,824,\qquad \text{APER}=0,176\\ Q&=\frac{[74-61(3)]^2}{74(3-1)}=\frac{(-109)^2}{148}=80,28\\ C_{pro}&=\left(\tfrac{26}{74}\right)^2+\left(\tfrac{16}{74}\right)^2+\left(\tfrac{32}{74}\right)^2=0,123+0,047+0,187=0,357\end{aligned}")
                  + "<p>Akurasi 82,4% > 1,25(0,357) = 0,446 dan Q > 3,841. Ketepatan per kelompok, Sangat Rentan 23/26 = 88,5%, Rentan 10/16 = 62,5%, Agak Rentan 28/32 = 87,5%. Kesalahan terbanyak 5 wilayah Rentan tertebak Agak Rentan.</p>", "Contoh soal kedua (tiga kelompok)"),

           kepala("D2. Cara menduga kesalahan dan seleksi variabel", False, "Soal konsep validasi atau prosedur stepwise", "Mengenali istilah"),
           tabel(["Istilah", "Arti"], [["Original (resubstitusi)", "Diuji pada data pembentuk fungsi, cenderung terlalu optimis"],
                                       ["Leave-one-out", "Dari n objek, n − 1 membentuk fungsi dan 1 diuji, diulang n kali"],
                                       ["Holdout", "Data dibagi acak menjadi data latih dan data uji"],
                                       ["PPER sederhana", "Kesalahan dari peluang posterior, dipakai bila proporsi sampel mendekati prior"],
                                       ["PPER berstrata", r"Dipakai bila proporsi sampel berbeda dari prior, bobot \(\pi_j/n_j\)"],
                                       ["Forward", "Mulai kosong, masukkan variabel terpenting satu per satu"], ["Backward", "Mulai penuh, keluarkan yang paling tidak penting satu per satu"],
                                       ["Stepwise", "Gabungan, variabel yang sudah masuk boleh keluar lagi"]], kiri=[1]),

           kepala("D3. Kalau salah satu tahap gagal", False, "Soal bertanya tindakan bila asumsi atau uji tidak terpenuhi", "Menentukan langkah lanjutan"),
           tabel(["Gagal", "Tindakan"], [["Box's M signifikan", "Pakai kovarians terpisah (QDA, SPSS Separate-groups) atau regresi logistik. Box's M sensitif terhadap sampel besar, sering dipakai α = 0,001"],
                                         ["Wilks tidak signifikan", "Kelompok tidak dapat dibedakan, analisis berhenti"], ["Multikolinearitas", "Buang salah satu variabel yang berkorelasi tinggi atau pakai stepwise"],
                                         ["Tidak normal", "Transformasi data atau regresi logistik"], [r"Akurasi \(\le C_{pro}\)", "Model tidak berguna"]], kiri=[1]),
       )}

# =====================================================================
cs5 = {"id": "cs-ko-uji", "judul": "Cheat sheet E, korespondensi, konsep, syarat, uji χ²", "cetak": True,
       "meta": "Interdependensi, syarat frekuensi harapan, frekuensi harapan, uji independensi, Cramér's V",
       "kenapa": "<p>Korespondensi tidak punya X dan Y. Dua variabel kategorik diperlakukan setara, satu menjadi baris dan satu menjadi kolom.</p>",
       "blok": T(
           kepala("E1. Konsep dan syarat data", True, "Soal konsep atau pemeriksaan syarat sebelum uji", "Memastikan data layak dianalisis",
                  r"Yang dicek frekuensi harapan \(E\), bukan frekuensi observasi \(O\). Paling banyak 20% sel dengan \(E<5\) dan tidak ada \(E<1\)."),
           tabel(["Unsur", "Isi"], [["Jenis teknik", "Interdependensi, eksploratif, tanpa asumsi distribusi"], ["Data", "Dua variabel kategorik (nominal atau ordinal), tabel kontingensi I × J"],
                                    ["Tujuan", "Mereduksi dimensi tabel, menggambarkan kedekatan antar baris, antar kolom, dan baris dengan kolom, menjelaskan pola χ² secara visual"],
                                    ["Syarat", "Frekuensi, satu objek dihitung sekali, kategori saling lepas, ada hubungan (χ² signifikan), syarat E terpenuhi"],
                                    ["Jarak", "Jarak χ² antar profil, jarak Euclidean antar titik di plot"], ["Hasil", "Plot korespondensi (perceptual map)"]], kiri=[1]),
           contoh("Tabel 3 × 4 (12 sel) punya 2 sel dengan E < 5 dan E terkecil 2,4. Apakah syarat χ² terpenuhi?",
                  D(r"\frac{2}{12}\times100\%=16,7\%\le20\%,\qquad E_{min}=2,4\ge1") + "<p>Syarat terpenuhi.</p>"),

           kepala("E2. Frekuensi harapan, uji χ², Cramér's V", True, "Tabel Correspondence Table, Expected Count, Chi-Square Tests", "Menguji hubungan dua variabel kategorik dan mengukur kekuatannya",
                  "Angka sel besar belum tentu tanda hubungan, karena bisa saja totalnya besar. Bandingkan O dengan E."),
           rumus(r"E_{ij}=\frac{n_{i\cdot}\,n_{\cdot j}}{n},\qquad \chi^2=\sum_{i=1}^{I}\sum_{j=1}^{J}\frac{(O_{ij}-E_{ij})^2}{E_{ij}},\qquad df=(I-1)(J-1)",
                 [["O_{ij}", "frekuensi observasi sel baris i kolom j"], ["E_{ij}", "frekuensi harapan bila kedua variabel saling bebas"], ["n_{i\\cdot}, n_{\\cdot j}", "total baris i dan total kolom j"],
                  ["n", "total keseluruhan"], ["I, J", "banyak kategori baris dan kolom"]], "Dipakai untuk uji independensi"),
           rumus(r"V=\sqrt{\frac{\chi^2}{n\,\min(I-1,\,J-1)}}", [["V", "Cramér's V, 0 sampai 1, makin besar makin kuat hubungannya"]], "Dipakai untuk mengukur kekuatan hubungan"),
           contoh("Sel ≥ 45 tahun × COD punya O = 50, total baris 120, total kolom 122, n = 640. Hitung E dan sumbangan χ²-nya. Output memberi χ² = 135,620 untuk tabel 4 × 5. Lakukan uji dan hitung Cramér's V.",
                  D(r"\begin{aligned}E&=\frac{120\times122}{640}=22,875\\ \frac{(O-E)^2}{E}&=\frac{(50-22,875)^2}{22,875}=\frac{735,77}{22,875}=32,17\\ df&=(4-1)(5-1)=12,\qquad \chi^2(0,05;12)=21,026\\ \chi^2_{hitung}&=135,620>21,026\;\Rightarrow\;H_0\text{ ditolak}\\ V&=\sqrt{\frac{135,620}{640\times3}}=\sqrt{0,0706}=0,266\end{aligned}")
                  + "<p>Usia dan metode pembayaran berhubungan dengan kekuatan sedang. Sel 25–34 × e-wallet punya O = 72 lebih besar dari E = 57,6, ini contoh sel yang mendukung asosiasi.</p>"),
           contoh("Tabel 2 × 2, O = [[30, 20], [10, 40]]. Lakukan uji χ² lengkap angkanya.",
                  D(r"\begin{aligned}&\text{Total baris }50,\,50;\;\text{total kolom }40,\,60;\;n=100\\ E_{11}&=\frac{50\times40}{100}=20,\quad E_{12}=30,\quad E_{21}=20,\quad E_{22}=30\\ \chi^2&=\frac{(30-20)^2}{20}+\frac{(20-30)^2}{30}+\frac{(10-20)^2}{20}+\frac{(40-30)^2}{30}\\ &=5+3,333+5+3,333=16,667\\ df&=1,\qquad \chi^2(0,05;1)=3,841\;\Rightarrow\;H_0\text{ ditolak}\\ V&=\sqrt{\frac{16,667}{100\times1}}=0,408\end{aligned}"), "Contoh soal kedua"),
       )}

# =====================================================================
cs6 = {"id": "cs-ko-inersia", "judul": "Cheat sheet F, korespondensi, profil, inersia, kebaikan plot", "cetak": True,
       "meta": "Massa, profil baris dan kolom, inersia, Summary, kontribusi, kualitas",
       "kenapa": "<p>Inersia adalah versi varians untuk data kategorik, yaitu seberapa jauh profil menyebar dari profil rata-rata.</p>",
       "blok": T(
           kepala("F1. Massa dan profil", True, "Tabel Row Profiles dan Column Profiles", "Membandingkan komposisi kategori yang ukurannya berbeda"),
           rumus(r"r_i=\frac{n_{i\cdot}}{n},\qquad c_j=\frac{n_{\cdot j}}{n},\qquad \text{profil baris}=\frac{n_{ij}}{n_{i\cdot}},\qquad \text{profil kolom}=\frac{n_{ij}}{n_{\cdot j}}",
                 [["r_i", "massa baris i"], ["c_j", "massa kolom j, juga profil baris rata-rata (centroid)"], ["n_{ij}", "frekuensi sel"]], "Dipakai untuk membaca profil"),
           contoh("Baris < 25 tahun berisi 68, 40, 18, 6, 28 (total 160), dan kolom e-wallet totalnya 194 dari n = 640. Hitung profil sel pertama dan massa kolom e-wallet, lalu bandingkan.",
                  D(r"\text{profil}=\frac{68}{160}=0,425,\qquad c_{\text{e-wallet}}=\frac{194}{640}=0,303")
                  + "<p>Pelanggan < 25 tahun memakai e-wallet 42,5%, di atas rata-rata 30,3%. Profil di atas massa berarti kecenderungan khas kategori itu.</p>"),

           kepala("F2. Inersia dan tabel Summary", True, "Tabel Summary, termasuk kolom yang dihapus", "Menentukan persen informasi yang ditangkap plot dan memilih banyak dimensi"),
           rumus(r"\mathrm{In}=\frac{\chi^2}{n}=\sum_{k}\lambda_k^2=\sum_i r_i\,d_i^2,\qquad \tau_k=\frac{\lambda_k^2}{\sum_k\lambda_k^2},\qquad K_{maks}=\min(I-1,\,J-1)",
                 [[r"\mathrm{In}", "inersia total"], [r"\lambda_k", "singular value dimensi k"], [r"\lambda_k^2", "inersia dimensi k (kolom Inertia), sama dengan eigenvalue"],
                  ["d_i", "jarak χ² profil baris i ke centroid"], [r"\tau_k", "proporsi inersia dimensi k"], ["K_{maks}", "banyak dimensi maksimum"]], "Dipakai untuk melengkapi tabel Summary"),
           contoh("Singular value e-commerce 0,399; 0,228; 0,025 dengan χ² = 135,620 dan n = 640. Hitung inersia tiap dimensi, inersia total, proporsi, dan kumulatif dua dimensi.",
                  D(r"\begin{aligned}\lambda_1^2&=0,399^2=0,159,\quad \lambda_2^2=0,228^2=0,052,\quad \lambda_3^2=0,025^2=0,001\\ \mathrm{In}&=\frac{135,620}{640}=0,212\\ \tau_1&=\frac{0,159}{0,212}=0,752,\qquad \tau_2=\frac{0,052}{0,212}=0,245\\ \tau_1+\tau_2&=0,997=99,7\%\ge80\%\\ K_{maks}&=\min(3,4)=3\end{aligned}")
                  + "<p>Plot dua dimensi sangat baik mewakili tabel.</p>"),

           kepala("F3. Kontribusi dan kualitas titik", True, "Tabel Overview Row Points dan Overview Column Points", "Menentukan arti dimensi dan ketepatan posisi titik",
                  "Kontribusi dibaca per kolom dimensi (titik mana yang membentuk dimensi). Kualitas dibaca per baris titik. Arah titik dibaca dari tanda skor."),
           rumus(r"\text{batas kontribusi}=\frac{1}{I}\;\text{(baris)}\;\text{atau}\;\frac{1}{J}\;\text{(kolom)},\qquad \text{kualitas}=\cos_1^2+\cos_2^2",
                 [[r"\text{Of Point to Inertia of Dimension}", "kontribusi titik ke dimensi, satu kolom dijumlah sama dengan 1"],
                  [r"\text{Of Dimension to Inertia of Point}", "bagian inersia titik yang dijelaskan tiap dimensi, kolom Total adalah kualitas"],
                  [r"\text{kualitas}", "mendekati 1 berarti posisi akurat, kurang dari 0,5 hati-hati"]], "Dipakai untuk membaca Overview"),
           contoh("Overview Row Points, ≥ 45 tahun punya massa 0,188, skor dimensi 1 = 1,044, kontribusi ke dimensi 1 = 0,512, kualitas 1,000, sedangkan < 25 tahun skor −0,589 dan kontribusi 0,217. Jarak χ² profil ≥ 45 ke centroid 0,708. Tafsirkan.",
                  D(r"\begin{aligned}\text{batas}&=\frac{1}{4}=0,250\;\Rightarrow\;0,512>0,250\\ \text{inersia titik}&=r_i\,d_i^2=0,1875\times0,708^2=0,094\end{aligned}")
                  + "<p>Dimensi 1 terutama dibentuk ≥ 45 tahun di sisi positif, berseberangan dengan < 25 tahun di sisi negatif, sehingga dimensi 1 membedakan pelanggan muda dan senior. Kualitas 1,000 berarti posisinya akurat. Inersia titik 0,094 sama dengan kolom Inertia di output.</p>"),
       )}

# =====================================================================
cs7 = {"id": "cs-ko-jarak", "judul": "Cheat sheet G, korespondensi, jarak, plot, MCA", "cetak": True,
       "meta": "Jarak Euclidean dari skor, jarak χ² dari profil, membaca plot, MCA",
       "kenapa": "<p>Jarak Euclidean dihitung dari skor dimensi yang tercetak. Jarak χ² dihitung dari profil dan dibagi massa kolom, dan inilah jarak yang sebenarnya diwakili plot.</p>",
       "blok": T(
           kepala("G1. Jarak Euclidean baris ke kolom", True, "Tabel Overview Row Points dan Column Points, soal \"kategori mana paling dekat\"",
                  "Memastikan pasangan baris dan kolom yang berasosiasi, bukan menebak dari plot",
                  "Matriks jarak dihitung dari skor tercetak 3 desimal. Pada normalisasi symmetrical, jarak baris ke kolom bersifat pendekatan, jadi konfirmasi dengan profil."),
           rumus(r"d(i,j)=\sqrt{(x_{i1}-y_{j1})^2+(x_{i2}-y_{j2})^2}", [["(x_{i1},x_{i2})", "skor baris i pada dimensi 1 dan 2"], ["(y_{j1},y_{j2})", "skor kolom j pada dimensi 1 dan 2"]],
                 "Dipakai untuk matriks jarak"),
           contoh("Skor 35–44 tahun (0,368; 0,625) dan kartu kredit (0,457; 0,878). Hitung jaraknya.",
                  D(r"\begin{aligned}d&=\sqrt{(0,368-0,457)^2+(0,625-0,878)^2}=\sqrt{(-0,089)^2+(-0,253)^2}\\ &=\sqrt{0,007921+0,064009}=\sqrt{0,071930}=0,268\end{aligned}")),
           contoh("EAS 2025 no 15, skor >30–50 tahun (0,645; −0,489), >50 tahun (0,648; −0,015), kopi (0,621; −0,257). Usia mana paling dekat dengan kopi?",
                  D(r"\begin{aligned}d_{>30\text{–}50}&=\sqrt{(0,645-0,621)^2+(-0,489+0,257)^2}=\sqrt{0,000576+0,053824}=0,233\\ d_{>50}&=\sqrt{(0,648-0,621)^2+(-0,015+0,257)^2}=\sqrt{0,000729+0,058564}=0,244\end{aligned}")
                  + "<p>Terdekat >30–50 tahun, walaupun di plot >50 tahun tampak searah. Selalu hitung.</p>", "Contoh soal kedua"),

           kepala("G2. Jarak χ² antar profil", False, "Soal meminta jarak antar dua kategori baris atau jarak profil ke centroid", "Mengukur kemiripan profil sesungguhnya"),
           rumus(r"d_{\chi^2}(i,i')=\sqrt{\sum_{j=1}^{J}\frac{\left(\frac{n_{ij}}{n_{i\cdot}}-\frac{n_{i'j}}{n_{i'\cdot}}\right)^2}{c_j}},\qquad d_{\chi^2}(i,\text{centroid})=\sqrt{\sum_j\frac{\left(\frac{n_{ij}}{n_{i\cdot}}-c_j\right)^2}{c_j}}",
                 [[r"\frac{n_{ij}}{n_{i\cdot}}", "profil baris i"], ["c_j", "massa kolom j, pembagi yang memberi bobot lebih ke kategori jarang"]], "Dipakai untuk jarak antar profil"),
           contoh("Profil < 25 tahun (0,425; 0,250; 0,113; 0,038; 0,175) dan 25–34 tahun (0,379; 0,242; 0,158; 0,126; 0,095), massa kolom (0,303; 0,172; 0,203; 0,131; 0,191). Hitung jarak χ²-nya.",
                  D(r"\begin{aligned}d_{\chi^2}^2&=\frac{(0,046)^2}{0,303}+\frac{(0,008)^2}{0,172}+\frac{(-0,045)^2}{0,203}+\frac{(-0,088)^2}{0,131}+\frac{(0,080)^2}{0,191}\\ &=0,0070+0,0004+0,0101+0,0601+0,0338=0,1114\\ d_{\chi^2}&=\sqrt{0,1114}=0,334\end{aligned}")
                  + "<p>Profil keduanya mirip. Dengan normalisasi Row principal, jarak 2D antar baris di plot menjadi 0,329, hampir sama dengan jarak χ².</p>"),

           kepala("G3. Membaca plot dan MCA", False, "Soal interpretasi biplot atau konsep MCA", "Menafsirkan peta"),
           tabel(["Aturan", "Isi"], [["Titik (0, 0)", "Profil rata-rata"], ["Jauh dari pusat", "Profil khas"], ["Searah dari pusat dan berdekatan", "Berasosiasi kuat"],
                                     ["Berseberangan", "Jarang muncul bersama"], ["Arti dimensi", "Dari titik berkontribusi besar"], ["MCA", "Tiga variabel kategorik atau lebih, matriks indikator Z (0/1) dan matriks Burt berisi semua tabel silang dua arah, inersia dikoreksi Benzécri atau Greenacre"]], kiri=[1]),
       )}

# =====================================================================
cs8 = {"id": "cs-template", "judul": "Cheat sheet H, template uji hipotesis terisi", "cetak": True,
       "meta": "Lima uji dengan angka PPT, siap ditiru",
       "kenapa": "<p>Urutannya selalu hipotesis, tingkat signifikansi, statistik uji, daerah penolakan, keputusan, kesimpulan dalam konteks soal.</p>",
       "blok": T(
           teks(f'<p class="tengah">{flag(True)}</p>'),
           uji([["Hipotesis", I(r"H_0:\mu_{L,3}=\mu_{M,3}") + " (rata-rata rasio utang lancar dan macet sama)<br>" + I(r"H_1:\mu_{L,3}\ne\mu_{M,3}")],
                ["Tingkat signifikansi", I(r"\alpha=0,05")], ["Statistik uji", I(r"F=71,070,\;\Lambda=0,553,\;\text{Sig.}=0,000")],
                ["Daerah penolakan", I(r"H_0") + " ditolak jika " + I(r"F_{hitung}>F(0,05;1;88)=3,949") + " atau Sig. < α"],
                ["Keputusan", I(r"71,070>3,949") + ", H₀ ditolak"], ["Kesimpulan", "Rata-rata rasio utang debitur lancar dan macet berbeda signifikan"]], "1. Equality of Group Means"),
           uji([["Hipotesis", I(r"H_0:\boldsymbol\Sigma_L=\boldsymbol\Sigma_M") + " (matriks varians-kovarians homogen)<br>" + I(r"H_1:\boldsymbol\Sigma_L\ne\boldsymbol\Sigma_M")],
                ["Tingkat signifikansi", I(r"\alpha=0,05")], ["Statistik uji", I(r"M=5,840,\;F=0,555,\;\text{Sig.}=0,852")],
                ["Daerah penolakan", I(r"H_0") + " ditolak jika Sig. < α"], ["Keputusan", I(r"0,852>0,05") + ", H₀ gagal ditolak"],
                ["Kesimpulan", "Matriks varians-kovarians kedua kelompok homogen, fungsi linear layak"]], "2. Box's M"),
           uji([["Hipotesis", I(r"H_0:\boldsymbol\mu_L=\boldsymbol\mu_M") + " (fungsi diskriminan tidak signifikan)<br>" + I(r"H_1:\boldsymbol\mu_L\ne\boldsymbol\mu_M")],
                ["Tingkat signifikansi", I(r"\alpha=0,05")], ["Statistik uji", I(r"\Lambda=0,403,\;\chi^2=78,164,\;df=4")],
                ["Daerah penolakan", I(r"H_0") + " ditolak jika " + I(r"\chi^2_{hitung}>\chi^2(0,05;4)=9,488")], ["Keputusan", I(r"78,164>9,488") + ", H₀ ditolak"],
                ["Kesimpulan", "Fungsi diskriminan signifikan membedakan debitur lancar dan macet"]], "3. Wilks' Lambda"),
           uji([["Hipotesis", "H₀: ketepatan klasifikasi sama dengan tebakan acak<br>H₁: ketepatan klasifikasi lebih baik dari tebakan acak"],
                ["Tingkat signifikansi", I(r"\alpha=0,01")], ["Statistik uji", I(r"Q=\frac{[90-77(2)]^2}{90(1)}=45,51")],
                ["Daerah penolakan", I(r"H_0") + " ditolak jika " + I(r"Q>\chi^2(0,01;1)=6,635")], ["Keputusan", I(r"45,51>6,635") + ", H₀ ditolak"],
                ["Kesimpulan", "Fungsi mengklasifikasikan debitur jauh lebih baik dari tebakan acak"]], "4. Press's Q"),
           uji([["Hipotesis", "H₀: usia dan metode pembayaran saling bebas<br>H₁: usia dan metode pembayaran berhubungan"],
                ["Tingkat signifikansi", I(r"\alpha=0,05")], ["Statistik uji", I(r"\chi^2=135,620,\;df=12,\;\text{Sig.}=0,000")],
                ["Daerah penolakan", I(r"H_0") + " ditolak jika " + I(r"\chi^2_{hitung}>\chi^2(0,05;12)=21,026")], ["Keputusan", I(r"135,620>21,026") + ", H₀ ditolak"],
                ["Kesimpulan", "Usia dan metode pembayaran berhubungan, analisis korespondensi layak dilanjutkan"]], "5. Uji χ² independensi"),
       )}

CS_STEPS = [cs1, cs2, cs3, cs4, cs5, cs6, cs7, cs8]
