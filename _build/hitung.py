"""Hitung semua angka Panduan EAS Multivariat 2026 -> hasil.json.
Kasus utama = angka PPT W14 (UMKM 90 debitur) dan W15 (usia x metode bayar 640 pelanggan).
Kasus simulasi = data rekaan seed tetap (uji mutu batch, shift x jenis cacat)."""
import json
import numpy as np
from scipy import stats

H = {}

# ================= PPT W14: UMKM =================
U = dict(
    var=["X₁ Omzet", "X₂ Lama usaha", "X₃ Rasio utang", "X₄ Tenaga kerja"],
    n=[50, 40], N=90, p=4, g=2,
    mean=[[83.360, 9.260, 45.036, 11.820], [63.615, 5.825, 64.950, 10.950], [74.584, 7.733, 53.887, 11.433]],
    sd=[[16.497, 2.783, 10.997, 4.109], [19.154, 2.659, 11.307, 3.587], [20.198, 3.211, 14.887, 3.889]],
    eq=[[0.761, 27.579], [0.714, 35.206], [0.553, 71.070], [0.988, 1.114]],
    eq_sig=[0.000, 0.000, 0.000, 0.294],
    logdet=[15.067, 14.693, 14.968], boxM=5.840, boxF=0.555, boxdf1=10, boxdf2=33076.737, boxsig=0.852,
    kor=[[1, 0.195, 0.002, 0.444], [0.195, 1, 0.039, 0.287], [0.002, 0.039, 1, 0.103], [0.444, 0.287, 0.103, 1]],
    tol=[0.796, 0.912, 0.987, 0.752], vif=[1.257, 1.097, 1.013, 1.330],
    eig=1.482, rc=0.773, wilks=0.403, chi=78.164, chidf=4,
    std=[0.439, 0.513, -0.742, -0.174],
    struct=[["X₃ Rasio utang", -0.738], ["X₂ Lama usaha", 0.520], ["X₁ Omzet", 0.460], ["X₄ Tenaga kerja", 0.092]],
    unstd=[0.025, 0.188, -0.067, -0.045], const=0.799,
    cf=[[0.236, 0.176], [0.878, 0.423], [0.353, 0.514], [0.022, 0.130], [-22.698, -24.959]],
    baru={"A": [78, 10, 48, 10], "B": [60, 5, 68, 12]},
    klas=[[43, 7], [6, 34]], klas_cv=[[43, 7], [6, 34]],
)
N, g, p = U["N"], U["g"], U["p"]
n1, n2 = U["n"]
lam = U["eig"]
U["wilks_hit"] = 1 / (1 + lam)
U["rc_hit"] = (lam / (1 + lam)) ** 0.5
U["rc2"] = U["rc"] ** 2
U["chi_hit"] = -(N - 1 - (p + g) / 2) * np.log(U["wilks"])
U["chi_tab"] = stats.chi2.ppf(0.95, p * (g - 1))
U["F_tab"] = stats.f.ppf(0.95, g - 1, N - g)
U["eq_lam_hit"] = [1 / (1 + F * (g - 1) / (N - g)) for _, F in U["eq"]]
U["box_Ftab"] = stats.f.ppf(0.95, 10, 33076.737)
# centroid dari eigenvalue: n1 z1 + n2 z2 = 0 dan n1 z1^2 + n2 z2^2 = lambda (N-g)
z2 = -np.sqrt(lam * (N - g) / (n2 + n1 * (n2 / n1) ** 2))
z1 = -n2 * z2 / n1
U["cent"] = [z1, z2]
U["cent_dari_mean"] = [U["const"] + sum(a * x for a, x in zip(U["unstd"], U["mean"][k])) for k in (0, 1)]
U["zcut_sama"] = (z1 + z2) / 2
U["zcut_beda"] = (n1 * z2 + n2 * z1) / N
for k, x in U["baru"].items():
    U["Z" + k] = U["const"] + sum(a * v for a, v in zip(U["unstd"], x))
    U["C" + k] = [U["cf"][4][j] + sum(U["cf"][i][j] * x[i] for i in range(4)) for j in (0, 1)]
benar = U["klas"][0][0] + U["klas"][1][1]
U["benar"] = benar
U["akurasi"] = benar / N
U["aper"] = 1 - benar / N
U["pressQ"] = (N - benar * g) ** 2 / (N * (g - 1))
U["q_tab1"] = stats.chi2.ppf(0.99, 1)
U["q_tab5"] = stats.chi2.ppf(0.95, 1)
U["cpro"] = (n1 / N) ** 2 + (n2 / N) ** 2
U["cmax"] = n1 / N
U["sens"] = [U["klas"][0][0] / n1, U["klas"][1][1] / n2]
# lampiran matriks 2x2 (X1, X2)
s1, s2 = np.array(U["sd"][0][:2]), np.array(U["sd"][1][:2])
v = ((n1 - 1) * s1 ** 2 + (n2 - 1) * s2 ** 2) / (N - 2)
cov = U["kor"][0][1] * np.sqrt(v[0] * v[1])
Sp = np.array([[v[0], cov], [cov, v[1]]])
d = np.array(U["mean"][0][:2]) - np.array(U["mean"][1][:2])
det = np.linalg.det(Sp)
inv = np.linalg.inv(Sp)
a = inv @ d
m = 0.5 * a @ (np.array(U["mean"][0][:2]) + np.array(U["mean"][1][:2]))
xA = np.array(U["baru"]["A"][:2]); xB = np.array(U["baru"]["B"][:2])
U["mat"] = dict(var1=v.tolist(), cov=cov, Sp=Sp.tolist(), det=det, inv=inv.tolist(), d=d.tolist(), a=a.tolist(), m=m,
                yA=float(a @ xA), yB=float(a @ xB), msum=(np.array(U["mean"][0][:2]) + np.array(U["mean"][1][:2])).tolist())
H["U"] = U

# ================= EAS 2025 no 11 (3 kelompok) =================
K3 = np.array([[23, 3, 0], [1, 10, 5], [2, 2, 28]])
n11 = dict(m=K3.tolist(), N=int(K3.sum()), benar=int(np.trace(K3)))
n11["akurasi"] = n11["benar"] / n11["N"]; n11["aper"] = 1 - n11["akurasi"]
n11["Q"] = (n11["N"] - n11["benar"] * 3) ** 2 / (n11["N"] * 2)
nk = K3.sum(1); n11["nk"] = nk.tolist()
n11["cpro"] = float(((nk / nk.sum()) ** 2).sum()); n11["cmax"] = float(nk.max() / nk.sum())
n11["per"] = (np.diag(K3) / nk).tolist()
H["n11"] = n11

# ================= EAS 2025 no 14-15 =================
rowM = {"<20 Tahun": (-1.019, -0.268), "20–30 Tahun": (-0.086, 0.653), ">30–50 Tahun": (0.645, -0.489), ">50 Tahun": (0.648, -0.015)}
colM = {"Kopi": (0.621, -0.257), "Teh": (-0.049, 0.630), "Jus": (-1.133, -0.306)}
H["minum"] = {"row": rowM, "col": colM,
              "jarak": {r: {c: float(np.hypot(x - u, y - w)) for c, (u, w) in colM.items()} for r, (x, y) in rowM.items()}}


# ================= Korespondensi umum =================
def ca(O):
    O = np.array(O, float); n = O.sum(); P = O / n
    r = P.sum(1); c = P.sum(0)
    E = np.outer(O.sum(1), O.sum(0)) / n
    chi = ((O - E) ** 2 / E).sum()
    S = np.diag(r ** -0.5) @ (P - np.outer(r, c)) @ np.diag(c ** -0.5)
    Uu, sv, Vt = np.linalg.svd(S, full_matrices=False)
    K = min(O.shape) - 1
    sv = sv[:K]; Uu = Uu[:, :K]; V = Vt.T[:, :K]
    # tanda mengikuti kebiasaan SPSS di PPT (dicocokkan di luar)
    stdR = np.diag(r ** -0.5) @ Uu; stdC = np.diag(c ** -0.5) @ V
    prR = stdR * sv; prC = stdC * sv
    scR = stdR * np.sqrt(sv); scC = stdC * np.sqrt(sv)      # symmetrical SPSS
    inR = (r[:, None] * prR ** 2).sum(1); inC = (c[:, None] * prC ** 2).sum(1)
    ctR = r[:, None] * stdR ** 2; ctC = c[:, None] * stdC ** 2
    qR = r[:, None] * prR ** 2 / inR[:, None]; qC = c[:, None] * prC ** 2 / inC[:, None]
    rp = O / O.sum(1, keepdims=True); cp = O / O.sum(0, keepdims=True)
    d_cent = np.sqrt((((rp - c) ** 2) / c).sum(1))
    return dict(O=O.tolist(), n=n, r=r.tolist(), c=c.tolist(), rt=O.sum(1).tolist(), ct=O.sum(0).tolist(), E=E.tolist(), chi=chi,
                df=(O.shape[0] - 1) * (O.shape[1] - 1), sig=stats.chi2.sf(chi, (O.shape[0] - 1) * (O.shape[1] - 1)),
                chitab=stats.chi2.ppf(0.95, (O.shape[0] - 1) * (O.shape[1] - 1)), sv=sv.tolist(), inr=(sv ** 2).tolist(), tot=float((sv ** 2).sum()),
                prop=(sv ** 2 / (sv ** 2).sum()).tolist(), scR=scR.tolist(), scC=scC.tolist(), inR=inR.tolist(), inC=inC.tolist(),
                ctR=ctR.tolist(), ctC=ctC.tolist(), qR=qR.tolist(), qC=qC.tolist(), rp=rp.tolist(), cp=cp.tolist(), dcent=d_cent.tolist(),
                cramer=float(np.sqrt(chi / n / K)), K=K, minE=float(E.min()),
                cellchi=((O - E) ** 2 / E).tolist(), prR=prR.tolist(), prC=prC.tolist())


def fiksTanda(R, ref):
    """samakan tanda dimensi dengan acuan (skor baris pertama)."""
    for k in range(2):
        if np.sign(R["scR"][0][k]) != np.sign(ref[k]):
            for key in ("scR", "scC", "prR", "prC"):
                for row in R[key]:
                    row[k] = -row[k]
    return R


E = ca([[68, 40, 18, 6, 28], [72, 46, 30, 24, 18], [40, 18, 48, 38, 26], [14, 6, 34, 16, 50]])
E = fiksTanda(E, (-0.589, -0.487))
E["baris"] = ["< 25 th", "25–34 th", "35–44 th", "≥ 45 th"]
E["kolom"] = ["E-wallet", "Paylater", "Transfer bank", "Kartu kredit", "COD"]
E["jarak"] = [[float(np.hypot(a[0] - b[0], a[1] - b[1])) for b in E["scC"]] for a in E["scR"]]
rp = np.array(E["rp"]); c = np.array(E["c"])
E["d_r12"] = float(np.sqrt((((rp[0] - rp[1]) ** 2) / c).sum()))
E["lr"] = 139.090
H["E"] = E

# ================= Simulasi diskriminan: uji mutu batch =================
rng = np.random.default_rng(20261213)
n1s, n2s = 34, 26
cov = np.array([[9.0, 1.2, -1.5], [1.2, 1.0, -0.3], [-1.5, -0.3, 4.0]])
X1 = np.round(rng.multivariate_normal([180, 12.0, 30], cov, n1s), 1)
X2 = np.round(rng.multivariate_normal([184.5, 13.4, 29.4], cov, n2s), 1)
X = np.vstack([X1, X2]); gg = np.array([1] * n1s + [2] * n2s); Ns, ps = X.shape
mi = [X1.mean(0), X2.mean(0)]; xb = X.mean(0)
Si = [np.cov(X1.T), np.cov(X2.T)]
W = (n1s - 1) * Si[0] + (n2s - 1) * Si[1]
B = n1s * np.outer(mi[0] - xb, mi[0] - xb) + n2s * np.outer(mi[1] - xb, mi[1] - xb)
Spp = W / (Ns - 2); T = W + B
eq = []
for j in range(ps):
    F = B[j, j] / (W[j, j] / (Ns - 2))
    eq.append([W[j, j] / T[j, j], F, stats.f.sf(F, 1, Ns - 2)])
k = 2
M = (Ns - k) * np.log(np.linalg.det(Spp)) - sum((x - 1) * np.log(np.linalg.det(S)) for x, S in zip([n1s, n2s], Si))
c1 = (1 / (n1s - 1) + 1 / (n2s - 1) - 1 / (Ns - k)) * (2 * ps * ps + 3 * ps - 1) / (6 * (ps + 1) * (k - 1))
c2 = (1 / (n1s - 1) ** 2 + 1 / (n2s - 1) ** 2 - 1 / (Ns - k) ** 2) * (ps - 1) * (ps + 2) / (6 * (k - 1))
bdf1 = (k - 1) * ps * (ps + 1) / 2; bdf2 = (bdf1 + 2) / (c2 - c1 ** 2); bF = M * (1 - c1 - bdf1 / bdf2) / bdf1
ev, vec = np.linalg.eig(np.linalg.inv(W) @ B)
i0 = np.argmax(ev.real); l1 = float(ev.real[i0]); vv = vec[:, i0].real
vv = vv / np.sqrt(vv @ Spp @ vv)
if (mi[0] - xb) @ vv < 0: vv = -vv            # Lolos di sisi positif
const = float(-vv @ xb)
std = vv * np.sqrt(np.diag(Spp)); struct = (Spp @ vv) / np.sqrt(np.diag(Spp))
cent = [float(vv @ m_ + const) for m_ in mi]
Lw = 1 / (1 + l1); chiW = -(Ns - 1 - (ps + k) / 2) * np.log(Lw)
score = X @ vv + const
cut = (cent[0] + cent[1]) / 2
pred = np.where(score > cut, 1, 2)
cm = [[int(((gg == a) & (pred == b)).sum()) for b in (1, 2)] for a in (1, 2)]
Spi = np.linalg.inv(Spp)
cf = [(Spi @ m_).tolist() + [float(-0.5 * m_ @ Spi @ m_ + np.log(0.5))] for m_ in mi]
H["S"] = dict(var=["X₁ Suhu oven (°C)", "X₂ Kadar air (%)", "X₃ Waktu tekan (detik)"], n=[n1s, n2s], N=Ns,
              mean=[m_.tolist() for m_ in mi] + [xb.tolist()], sd=[np.sqrt(np.diag(S)).tolist() for S in Si] + [X.std(0, ddof=1).tolist()],
              eq=eq, boxM=M, boxF=bF, bdf1=bdf1, bdf2=bdf2, boxsig=stats.f.sf(bF, bdf1, bdf2),
              logdet=[float(np.log(np.linalg.det(S))) for S in Si] + [float(np.log(np.linalg.det(Spp)))],
              eig=l1, rc=float(np.sqrt(l1 / (1 + l1))), wilks=Lw, chi=chiW, chisig=stats.chi2.sf(chiW, ps), chitab=stats.chi2.ppf(0.95, ps),
              std=std.tolist(), struct=struct.tolist(), unstd=vv.tolist(), const=const, cent=cent, cut=cut,
              cm=cm, cf=cf, Ftab=stats.f.ppf(0.95, 1, Ns - 2))
S_ = H["S"]
S_["benar"] = cm[0][0] + cm[1][1]
S_["Q"] = (Ns - S_["benar"] * 2) ** 2 / Ns
S_["cpro"] = (n1s / Ns) ** 2 + (n2s / Ns) ** 2
S_["baru"] = [184.0, 13.6, 29.0]
S_["Zbaru"] = const + float(vv @ np.array(S_["baru"]))

# ================= Simulasi korespondensi: shift x jenis cacat =================
C = ca([[42, 18, 12, 28], [30, 26, 20, 24], [14, 40, 36, 10]])
C["baris"] = ["Pagi", "Siang", "Malam"]; C["kolom"] = ["Retak", "Gores", "Penyok", "Warna"]
C["jarak"] = [[float(np.hypot(a[0] - b[0], a[1] - b[1])) for b in C["scC"]] for a in C["scR"]]
H["C"] = C

# ================= Tabel uji =================
H["tab_chi"] = [[d] + [float(stats.chi2.ppf(1 - a, d)) for a in (0.10, 0.05, 0.01)] for d in range(1, 31)]
df2s = list(range(1, 31)) + [40, 50, 60, 80, 100, 120, 10 ** 9]
H["tab_F"] = [[d2] + [float(stats.f.ppf(0.95, d1, d2)) for d1 in range(1, 11)] for d2 in df2s]


def bersih(o):
    if isinstance(o, dict): return {k: bersih(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)): return [bersih(v) for v in o]
    if isinstance(o, (np.floating,)): return float(o)
    if isinstance(o, (np.integer,)): return int(o)
    if isinstance(o, np.ndarray): return bersih(o.tolist())
    return o


json.dump(bersih(H), open("hasil.json", "w"), ensure_ascii=False, indent=1)
u = H["U"]; e = H["E"]
print("UMKM wilks", round(u["wilks_hit"], 3), "rc", round(u["rc_hit"], 3), "chi", round(u["chi_hit"], 3), "tab", round(u["chi_tab"], 3), "Ftab", round(u["F_tab"], 3))
print("eqlam", [round(x, 3) for x in u["eq_lam_hit"]], "cent", [round(x, 3) for x in u["cent"]], [round(x, 3) for x in u["cent_dari_mean"]])
print("cut", round(u["zcut_sama"], 3), round(u["zcut_beda"], 3), "ZA", round(u["ZA"], 3), "ZB", round(u["ZB"], 3), "CA", [round(x, 3) for x in u["CA"]], "CB", [round(x, 3) for x in u["CB"]])
print("Q", round(u["pressQ"], 2), "cpro", round(u["cpro"], 3), "mat a", u["mat"]["a"], "m", u["mat"]["m"], u["mat"]["yA"], u["mat"]["yB"])
print("n11", H["n11"]["akurasi"], H["n11"]["Q"], H["n11"]["cpro"])
print("minum", {r: min(v, key=v.get) for r, v in H["minum"]["jarak"].items()}, H["minum"]["jarak"][">30–50 Tahun"], H["minum"]["jarak"][">50 Tahun"])
print("E chi", round(e["chi"], 3), "sv", np.round(e["sv"], 3), "prop", np.round(e["prop"], 3), "cramer", round(e["cramer"], 3), "minE", e["minE"])
print("scR", np.round(e["scR"], 3)[:, :2].tolist()); print("scC", np.round(e["scC"], 3)[:, :2].tolist())
print("inR", np.round(e["inR"], 3), "ctR", np.round(e["ctR"], 3)[:, :2].tolist(), "qR", np.round(e["qR"], 3)[:, :2].tolist())
print("jarak", np.round(e["jarak"], 3).tolist()); print("dcent", np.round(e["dcent"], 3), "d12", round(e["d_r12"], 3))
s = H["S"]; print("SIM dis eq", np.round(s["eq"], 3).tolist(), "box", round(s["boxM"], 3), round(s["boxsig"], 3), "eig", round(s["eig"], 3), "wilks", round(s["wilks"], 3), "chi", round(s["chi"], 2), "cm", s["cm"], "cent", np.round(s["cent"], 3), "struct", np.round(s["struct"], 3), "Z", round(s["Zbaru"], 3))
c = H["C"]; print("SIM ca chi", round(c["chi"], 3), c["df"], "prop", np.round(c["prop"], 3), "scR", np.round(c["scR"], 3).tolist(), "scC", np.round(c["scC"], 3).tolist(), "minE", round(c["minE"], 2))
