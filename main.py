data_siswa = {}

while True:
    print("\n==== Menu Data Siswa ====")
    print("1. Tambah Data Siswa")
    print("2. Lihat Data Siswa")
    print("3. Ubah Data Siswa")
    print("4. Hapus Data Siswa")
    print("5. Keluar")

    pilihan = input("Pilih Menu(1-5):")
    if pilihan == "1":
        nisn = input("Masukkan NISN:")
        nama = input("Masukkan Nama:")
        kelas = input("Masukkan Kelas:")
        data_siswa[nisn] = {
            "nama" : nama,
            "kelas" : kelas
        }
        print("Data siswa berhasil ditambahkan")
    elif pilihan == "2":
        if len(data_siswa)==0:
            print("Data siswa kosong.")
        else:
            print("\n---Daftar Siswa---")
            for nisn, data in data_siswa.items():
                print("NISN:",nisn)
                print("Nama: ",data["nama"])
                print("Kelas: ",data["kelas"])
                print("-----------")
    elif pilihan == "3":
        nisn = input("Masukkan NISN yang ingin diubah:")
        if nisn in data_siswa:
            nama_baru = input("Nama Baru:")
            kelas_baru = input("Kelas Baru:")
            data_siswa[nisn]["nama"]= nama_baru
            data_siswa[nisn]["kelas"]= kelas_baru
            print("Data berhasil diubah")
        else:
            print("NISN tidak ditemukan")
    elif pilihan == "4":
        nisn = input("Masukkan NISN yang ingin dihapus")
        if nisn in data_siswa:
            del data_siswa[nisn]
            print("Data berhasil dihapus")
        else:
            print("NISN tidak ditemukan")
    elif pilihan == "5":
        print("Terima kasih, program selesai.")
        break
