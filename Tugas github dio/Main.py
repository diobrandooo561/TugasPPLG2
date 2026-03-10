NamaOwner = input ("Masukkan Nama Owner : ") 
Password = input ("Masukkan Password : ")

NamaOwnerYangBenar = "Adios"
PasswordYangBenar = "diogans123"
def login():
    if NamaOwner ==  NamaOwnerYangBenar and Password:
        print("Login Berhasil")
    else:
        print("login gagal")
listActionFigure = [ ]

def Tambah_data():
    nama = input("Nama Action Figure : ")
    ActionFigure = {
         "nama": nama,
    }

    listActionFigure.append(ActionFigure)
    print("Action Figure Berhasil Disimpan")

def hapus_list():
    if len(listActionFigure)>0:
         nomor=int(input("pilih nomor yang mau dihapus:"))-1
    if nomor<len(listActionFigure):
            listActionFigure.pop(nomor)

            print("ActionFigure berhasil dihapus")

def lihat_ActionFigure():
    if len(listActionFigure)==0:
          print("Belum ada Action Figure")
    else:
          print("\n===LIST ACTION FIGURE===")
          for i, s in enumerate(listActionFigure,start=1):
               print(f"{i}. {s['nama']}-")
def menu():
     while True:
          print("\n===MENU UTAMA===")
          print("1.Tambah Action Figure")
          print("2.Hapus Action Figure")
          print("3.Lihat Action Figure")
          print("4.Keluar")

          pilih=input("Pilih Menu:")

          if pilih == "1":
               Tambah_data()
          elif pilih == "2":
               hapus_list()
          elif pilih == "3":
               lihat_ActionFigure()
          elif pilih == "4":
               print("Program selesai")
               break
          else:
               print("Menu Tidak Tersedia")

menu()