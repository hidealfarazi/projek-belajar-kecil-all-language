user = {
    "hide" : "hideaji01",
    "agus": "keren"
}

token = {
    "hideaji01" : "001",
    "keren" : "002"
}

tugas = {
    "001": [    
        {"judul" : "kamu pintar MTK", "selesai":False},
        {"judul" : "kamu pintar B.Ing", "selesai":False}
    ],
    "002": [
        {"judul" : "kamu pintar Mjj", "selesai":False},
        {"judul" : "kamu pintar B.Ing", "selesai":False}
    ]
}
logined = False

        





def login():
    global logined
    while True:
        usn = input("Masukkan username anda (input y untuk keluar) ")
        if usn in user:
            password = input("masukkan password anda ")
            while True:
                if user[usn] == password:
                    print("selamat datang")
                    print("proses selesai")
                    logined = True
                    return token[password]
                    
                else:
                    password = input("password salah coba masukkaan lagi (y untuk keluar) ")
                if password == "y":
                    return None
        elif usn == "y":
            return None
        else: 
           print("usn tidak ditemukan")
    



def getTugas(token):
    for i in range(len(tugas[token])):
        print(f"{i} judul: {tugas[token][i]['judul']} ")
        print(f"  selesai: {tugas[token][i]['selesai']} ")
        print("")
    
def tandaiSelesai(token):
    index = 0
    for i in range(len(tugas[token])):
            print(f"NO:{i+1}  judul: {tugas[token][i]['judul']} ")
            print(f"     selesai: {tugas[token][i]['selesai']} ")
            print("")
    while not index >= 1 or not index <= len(tugas[token]):
        try:
            index = int(input("tugas di nomor berapa yang ingin diganti? "))
        except ValueError:
                print("input ga valid")
    reverse = not tugas[token][index-1]["selesai"]
    tugas[token][index-1]["selesai"] = not tugas[token][index-1]["selesai"]
    print(f"Tugas ke-{index} anda telah diubah ke {reverse}")
    
        
    


def tambahTugas(token):
    global tugas
    
    tgs = input("masukkan tugasnya")
    status = None
    while status is None:
        statusI = input("masukkan keselesaian (t/f)")
        if statusI == "t":
            status = True
        elif statusI == "f":
            status = False
        else:
            print("input salah, cb lagi")
        
    dictTemp = {"judul" : tgs, "selesai" : status}
    tugas[token].append(dictTemp)
    
    

def mainLoop():
    global logined
    while True:
        if logined :
            choice = int(input("ketik 1 untuk lihat tugas, 2 untuk tambah tugas, 3 untuk menandai selesai, 4 untuk log out "))
            if choice == 1:
                getTugas(token)
            elif choice == 2:
                tambahTugas(token)
            elif choice == 3:
                tandaiSelesai(token)
            elif choice == 4:
                logined = False
            else:
                print("input tidak valid ")
        else:
            print("Mohon login terlebih dahulu ")
            token = login()
            if token is None:
                print("keluar")
                return None
   
    
mainLoop()
