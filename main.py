import random
import time

welcome_message = "SELAMAT DATANG DI SNAKE GOA!"

print("******************************************")
print(f"** {welcome_message.center(32)} **")
print("******************************************")

nama_user = input("Masukkan nama kamu: ")
print(f"\nHalo {nama_user}! Petualanganmu dimulai di dalam goa mistis.")


def pilih_level():
    print("\nPilih level keseruan:")
    print("1. Mudah  - 5 goa, 3 kesempatan, 1 jebakan")
    print("2. Menengah - 7 goa, 2 kesempatan, 2 jebakan")
    print("3. Sulit - 9 goa, 1 kesempatan, 3 jebakan")

    while True:
        pilihan = input("Level pilihanmu [1/2/3]: ")
        if pilihan in ["1", "2", "3"]:
            return int(pilihan)
        print("Input tidak valid. Masukkan 1, 2, atau 3.")


def get_level_settings(level):
    if level == 1:
        return 5, 3, 1
    if level == 2:
        return 7, 2, 2
    return 9, 1, 3


def tampilkan_goa(jumlah):
    atap = " " + "   ".join(["/^\\" for _ in range(jumlah)])
    badan = "  ".join(["[ ]" for _ in range(jumlah)])
    dasar = "   ".join(["\/" for _ in range(jumlah)])
    label = " ".join([str(i).center(3) for i in range(1, jumlah + 1)])
    print("\n" + atap)
    print(badan)
    print(dasar)
    print(label)


def tayang_animasi(teks, delay=0.3):
    for titik in range(3):
        print(f"{teks}{'.' * (titik + 1)}", end="\r", flush=True)
        time.sleep(delay)
    print(" " * 40, end="\r")


def buat_jebakan(jumlah_goa, jumlah_jebakan, snake_position):
    jebakan = set()
    while len(jebakan) < jumlah_jebakan:
        posisi = random.randint(1, jumlah_goa)
        if posisi != snake_position:
            jebakan.add(posisi)
    return jebakan


def main_game():
    level = pilih_level()
    jumlah_goa, kesempatan, jumlah_jebakan = get_level_settings(level)
    snake_position = random.randint(1, jumlah_goa)
    jebakan = buat_jebakan(jumlah_goa, jumlah_jebakan, snake_position)

    print(f"\nKamu memilih level {level}. Ada {jumlah_goa} goa, {kesempatan} kesempatan, dan {jumlah_jebakan} jebakan tersembunyi.")
    tampilkan_goa(jumlah_goa)

    for percobaan in range(1, kesempatan + 1):
        tayang_animasi("Mendeteksi goa")
        while True:
            try:
                pilihan_user = int(input(f"Percobaan {percobaan}/{kesempatan} - Tebak goa nomor berapa? [1..{jumlah_goa}]: "))
                if 1 <= pilihan_user <= jumlah_goa:
                    break
                print(f"Masukkan angka antara 1 dan {jumlah_goa}.")
            except ValueError:
                print("Input harus angka. Coba lagi.")

        print(f"Pilihan kamu: {pilihan_user}")

        if pilihan_user == snake_position:
            print(f"\n🎉 Selamat {nama_user}! Kamu berhasil menemukan ular di goa nomor {snake_position}.")
            print("Ular berhasil kamu keluarkan dari kegelapan!")
            print(r"""
   /^\/^\
  _|__|  O|
 \/     /~ 
  \____|____\
       \____/  
         ||     
         ||     
         ^^     
""")
            return True

        if pilihan_user in jebakan:
            print("\n💥 Awas jebakan! Kamu terperangkap di jebakan goa itu.")
            print(f"Sayang sekali, ular berada di goa nomor {snake_position}.")
            return False

        if pilihan_user < snake_position:
            arah = "lebih tinggi"
        else:
            arah = "lebih rendah"

        sisa = kesempatan - percobaan
        if sisa > 0:
            print(f"Tidak ada ular di goa itu. Coba goa yang {arah}. Sisa kesempatan: {sisa}")
            if random.random() < 0.4:
                print("Kamu menghindari sebuah jebakan kecil! Tetap waspada.")
        else:
            print(f"\nGame over! Ular berada di goa nomor {snake_position}.")
            return False


def ulangi_game():
    while True:
        jawab = input("\nMau main lagi? (y/n): ").strip().lower()
        if jawab in ["y", "n"]:
            return jawab == "y"
        print("Jawaban tidak dikenali. Ketik y atau n.")


def main():
    print(f"\nHai {nama_user}, ayo mulai petualanganmu!")
    skor = 0

    while True:
        if main_game():
            skor += 1
            print(f"Skor kamu sekarang: {skor}")
        else:
            print(f"Skor akhir kamu: {skor}")

        if not ulangi_game():
            print(f"\nTerima kasih sudah bermain, {nama_user}! Sampai jumpa lagi.")
            break


if __name__ == "__main__":
    main()