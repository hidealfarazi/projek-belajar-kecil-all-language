
def check_kabisat(tahun):
    if tahun % 4 == 0:
        if tahun % 100 == 0:
            if tahun % 400 ==0:
                kabisat = True
            else:
                kabisat = False
        else:
            kabisat = True
    else:
        kabisat = False
    return kabisat

try:
    tahun_pilihan = int(input("Pilih tahun berapa? : "))
    if tahun_pilihan >= 0:
        hasil = check_kabisat(int(tahun_pilihan))
        if hasil :
            print("tahun yang anda pilih merupakan tahun kabisat")
        else:
            print("tahun yang anda pilih bukan tahun kabisat")
    else:
        print("Input ga valid")

except ValueError:
    print("Input ga valid")


