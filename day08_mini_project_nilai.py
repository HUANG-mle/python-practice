# Student Grade Calculator
# Day 8 - Mini Project 2
# Topics: dictionary, input, math operations, if/elif/else, f-string

siswa = {
    "nama": input("nama siswa: "),
    "nilai_mtk": int(input("nilai matematika: ")),
    "nilai_bhs": int(input("nilai bahasa: ")),
}

rata_rata = (siswa["nilai_mtk"] + siswa["nilai_bhs"]) / 2

if rata_rata >= 90:
    predikat = "A"
elif rata_rata >= 80:
    predikat = "B"
elif rata_rata >= 70:
    predikat = "C"
else:
    predikat = "D"

print(f"Nama     : {siswa['nama']}")
print(f"Rata-rata: {rata_rata}")
print(f"Predikat : {predikat}")
