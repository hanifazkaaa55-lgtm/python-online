import requests
import json
from datetime import datetime, timedelta

def tampilkan_header():
    """Menampilkan header aplikasi"""
    print("=" * 60)
    print("         🕌 APLIKASI JADWAL SHOLAT INDONESIA 🕌")
    print("=" * 60)
    print()

def ambil_jadwal_sholat(kota, negara="Indonesia", tanggal=None):
    """
    Mengambil data jadwal sholat dari API Aladhan
    """
    try:
        base_url = "https://api.aladhan.com/v1/timingsByCity"
        
        params = {
            "city": kota,
            "country": negara,
            "method": 20
        }
        
        if tanggal:
            params["date"] = tanggal
        
        print(f"\n⏳ Mengambil data untuk {kota}...")
        response = requests.get(base_url, params=params, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            if data['code'] == 200:
                return data['data']
            else:
                print("❌ Data tidak ditemukan")
                return None
        else:
            print(f"❌ Error: Status code {response.status_code}")
            return None
            
    except requests.exceptions.Timeout:
        print("❌ Koneksi timeout. Coba lagi nanti.")
    except requests.exceptions.ConnectionError:
        print("❌ Tidak dapat terhubung ke internet.")
    except Exception as e:
        print(f"❌ Terjadi kesalahan: {str(e)}")
    
    return None

def tampilkan_jadwal(data):
    if not data:
        return
    
    timings = data['timings']
    date_info = data['date']
    
    print("\n" + "=" * 60)
    print(f"📅 Tanggal: {date_info['readable']}")
    print(f"📅 Hijriah: {date_info['hijri']['day']} {date_info['hijri']['month']['en']} {date_info['hijri']['year']}")
    print("=" * 60)
    
    print(f"\n{'WAKTU SHOLAT':<20} {'JAM':<15}")
    print("-" * 35)
    
    waktu_sholat = {
        'Fajr': 'Subuh',
        'Dhuhr': 'Dzuhur',
        'Asr': 'Ashar',
        'Maghrib': 'Maghrib',
        'Isha': 'Isya'
    }
    
    for key_api, nama_indo in waktu_sholat.items():
        waktu = timings[key_api].split(' ')[0]
        print(f"🕌 {nama_indo:<17} {waktu:<15}")
    
    print("-" * 35)
    print(f"\nℹ  Imsak: {timings['Imsak'].split(' ')[0]}")
    print(f"🌅 Sunrise: {timings['Sunrise'].split(' ')[0]}")
    print(f"🌙 Midnight: {timings['Midnight'].split(' ')[0]}")

def cari_waktu_terdekat(data):
    if not data:
        return
    
    timings = data['timings']
    now = datetime.now()
    
    waktu_sholat = {
        'Subuh': timings['Fajr'],
        'Dzuhur': timings['Dhuhr'],
        'Ashar': timings['Asr'],
        'Maghrib': timings['Maghrib'],
        'Isya': timings['Isha']
    }
    
    print("\n" + "=" * 60)
    print("⏰ WAKTU SHOLAT TERDEKAT")
    print("=" * 60)
    
    waktu_terdekat = None
    selisih_terkecil = None
    
    for nama, waktu_str in waktu_sholat.items():
        jam, menit = map(int, waktu_str.split(' ')[0].split(':'))
        waktu_obj = now.replace(hour=jam, minute=menit, second=0, microsecond=0)
        selisih = (waktu_obj - now).total_seconds()
        
        if selisih > 0 and (selisih_terkecil is None or selisih < selisih_terkecil):
            selisih_terkecil = selisih
            waktu_terdekat = (nama, waktu_str.split(' ')[0])
    
    if waktu_terdekat:
        nama, waktu = waktu_terdekat
        jam = int(selisih_terkecil // 3600)
        menit = int((selisih_terkecil % 3600) // 60)
        print(f"\n⏰ {nama} ({waktu})")
        print(f"⏱  Sisa waktu: {jam} jam {menit} menit")
    else:
        print("\n✅ Semua waktu sholat hari ini telah berlalu.")

def tampilkan_menu():
    print("\n" + "=" * 60)
    print("MENU:")
    print("1. Jadwal hari ini")
    print("2. Jadwal besok")
    print("3. Jadwal tanggal tertentu")
    print("4. Waktu sholat terdekat")
    print("5. Ganti kota")
    print("6. Keluar")
    print("=" * 60)

def main():
    tampilkan_header()
    kota = input("🏙  Masukkan nama kota: ").strip()
    
    if not kota:
        print("❌ Nama kota tidak boleh kosong!")
        return
    
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu (1-6): ").strip()
        
        if pilihan == "1":
            tampilkan_jadwal(ambil_jadwal_sholat(kota))
        elif pilihan == "2":
            besok = (datetime.now() + timedelta(days=1)).strftime("%d-%m-%Y")
            tampilkan_jadwal(ambil_jadwal_sholat(kota, tanggal=besok))
        elif pilihan == "3":
            tanggal = input("Tanggal (DD-MM-YYYY): ").strip()
            tampilkan_jadwal(ambil_jadwal_sholat(kota, tanggal=tanggal))
        elif pilihan == "4":
            cari_waktu_terdekat(ambil_jadwal_sholat(kota))
        elif pilihan == "5":
            kota = input("🏙  Kota baru: ").strip()
        elif pilihan == "6":
            print("\nTerima kasih 🙏")
            break
        else:
            print("❌ Pilihan tidak valid")
        
        input("\nTekan ENTER untuk lanjut...")

# ✅ BARIS YANG DIBENARKAN
if __name__ == "__main__":
    main()
