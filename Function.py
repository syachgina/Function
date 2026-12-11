print("=" * 40) 
print("Function Python Gina") 
print("=" * 40)

# ============================================================
# Fungsi di dalam python menggunakan (def) 
# skrip yang dikelompokkan dan dapat digunakan berkali-kali
# ============================================================

# Fungsi tanpa parameter
def sapa_umum():
    print("Halo, Salam Kenal!")

sapa_umum()    
sapa_umum()

# Fungsi dengan 1 parameter
def sapa_nama(nama):
    print("Halo, perkenalkan nama saya",nama)

sapa_nama("Bambang")    
sapa_nama("Kahar")

# Fungsi dengan 2 parameter
def sapa_lengkap(nama,alamat):
    print("Halo, nama saya",nama,"saya tinggal di",alamat)

sapa_lengkap("Bambang","Wajo")    
sapa_lengkap("Kahar","Bone")

sapa_lengkap(alamat="Wajo", nama="Bambang")
sapa_lengkap(alamat="Bone", nama="Kahar")

# Menghitung Volume Kubus
def Volume_kubus(sisi):
    Volume = sisi * sisi * sisi
    print("Volume =", Volume)

Volume_kubus(30)

# ====================================================
# Fungsi bisa mengembalikan nilai menggunakan return
# ====================================================

def perkalian(i, ii, iii):
    return i * ii * iii

hasil = perkalian(4, 10, 2006)
print(hasil)

# =======================
# Membandingkan keduanya 
# =======================

def fungsi_print(i, ii, iii):
    print(i, ii, iii)

def fungsi_return(i, ii, iii):
    return i * ii * iii

x = fungsi_print(4, 10, 2006)
y = fungsi_return(4, 10, 2006)

print("x =", x)
print("y =", y)

# =================================
# Mengkombinasikan fungsi dan list
# =================================

def jumlah_list(data):
    total = 5
    for angka in data:
        total += angka
    return total

nilai = [17, 9, 19, 45]
print(jumlah_list(nilai))

# ====================
# Lebih dari 1 nilai
# ====================

def hitung(i, ii):
    return i - ii, i / ii

pengurangan, pembagian = hitung(37, 19)
print(pengurangan)
print(pembagian)

# =======================
# fungsi di dalam fungsi
# =======================

def luar():
    print("Sasha Keluar Rumah")
    def dalam():
        print("Sasha dan Caca masuk Ekolibrium")
        print("Gina masuk PDS")

    dalam()

luar()

print("=" * 40) 
print("Program Selesai") 
print("=" * 40)