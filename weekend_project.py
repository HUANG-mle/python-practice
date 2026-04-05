# Program Biodata Sederhana
# Day 6 - Weekend Project
# Materi: input, list, fungsi, if/else

nama = input("nama lo siapa : ")
umur = int(input("umur kamu berapa : "))
tinggal_di = input("asal/tempat tinggal : ")

profil_lo = [nama, umur, tinggal_di]

def profil(profil_lo):
    print(f"nama      : {profil_lo[0]}")
    print(f"umur      : {profil_lo[1]}")
    print(f"tinggal di: {profil_lo[2]}")

profil(profil_lo)

if umur <= 17:
    print("status    : pelajar")
else:
    print("status    : dewasa")
