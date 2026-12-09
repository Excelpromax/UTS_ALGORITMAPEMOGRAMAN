def hitung_ongkir(berat,anggota):
    if berat < 1 or berat > 10:
        return None
    if berat <= 2:
        ongkir = 10000
    else:
        ongkir = 10000 + 3000 * (berat - 2)
    if anggota:
        ongkir = ongkir * 0.9
    return ongkir

data = [(2,True), (5, False), (0, True), (3, True)]
pendapatan = 0
ditolak = 0

print ("=====Daftar ongkir koperasi=====")

for berat, anggota in data:
    hasil = hitung_ongkir(berat, anggota)
    if hasil is None:
        print("Berat", berat, "kg : ditolak(harus 1-10kg)")
        ditolak += 1
    else:
        print("Berat", berat, "kg : ongkir Rp", hasil)
        pendapatan += hasil
        
print("====TOTAL PENDAPATAN=====")

print("Total pendapatan : Rp", int (pendapatan))
print("Total pengiriman yang ditolak : ", ditolak)
