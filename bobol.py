import hashlib
import itertools
import string
import time


def buat_hash(password: str) -> str:
  """Mengubah password teks biasa menjadi hash SHA-256."""
  return hashlib.sha256(password.encode('utf-8')).hexdigest()


def pilih_charset(pilihan: str) -> str:
  """Menentukan ruang karakter (character set) berdasarkan skenario uji."""
  if pilihan == '1':
    return string.digits  # 0-9 (10 karakter)
  elif pilihan == '2':
    return string.ascii_lowercase  # a-z (26 karakter)
  elif pilihan == '3':
    return string.ascii_lowercase + string.digits  # a-z, 0-9 (36 karakter)
  elif pilihan == '4':
    return (
        string.ascii_letters + string.digits
    )  # a-z, A-Z, 0-9 (62 karakter)
  else:
    return (
        string.ascii_letters + string.digits + '!@#$%^&*'
    )  # Kompleks (70 karakter)


def simulasi_brute_force(
    target_hash: str, charset: str, max_panjang: int = 8
):
  """Melakukan iterasi kombinasi karakter secara sistematis (Brute Force)."""
  jumlah_percobaan = 0
  waktu_mulai = time.perf_counter()

  print(f'\n[INFO] Memulai serangan Brute Force...')
  print(
      f'[INFO] Total ruang karakter (Charset): {len(charset)} karakter unik'
  )
  print('[INFO] Sedang memproses kombinasi, mohon tunggu...\n')

  # Menguji kombinasi dari panjang 1 karakter hingga max_panjang
  for panjang in range(1, max_panjang + 1):
    # itertools.product menghasilkan semua permutasi berulang (Cartesian product)
    for kombinasi in itertools.product(charset, repeat=panjang):
      jumlah_percobaan += 1
      kandidat_password = ''.join(kombinasi)

      # Cocokkan hash kandidat dengan target hash
      if buat_hash(kandidat_password) == target_hash:
        waktu_selesai = time.perf_counter()
        durasi = waktu_selesai - waktu_mulai
        kecepatan = jumlah_percobaan / durasi if durasi > 0 else jumlah_percobaan
        return kandidat_password, jumlah_percobaan, durasi, kecepatan

  waktu_selesai = time.perf_counter()
  return None, jumlah_percobaan, (waktu_selesai - waktu_mulai), 0


if __name__ == '__main__':
  print('=' * 55)
  print('   SIMULASI SERANGAN BRUTE FORCE (UNTUK PENELITIAN)')
  print('=' * 55)

  password_target = input('Masukkan password uji coba (maks. 6 karakter): ')
  target_hash = buat_hash(password_target)

  print('\nPilih Ruang Karakter (Charset) Penyerang:')
  print('1. Hanya Angka (0-9)                  -> 10 karakter')
  print('2. Huruf Kecil (a-z)                  -> 26 karakter')
  print('3. Huruf Kecil + Angka (a-z, 0-9)     -> 36 karakter')
  print('4. Huruf Besar/Kecil + Angka          -> 62 karakter')
  print('5. Kombinasi Lengkap (+ Simbol)       -> 70 karakter')

  opsi = input('Pilih skenario (1-5): ').strip()
  charset_terpilih = pilih_charset(opsi)

  # Jalankan simulasi
  hasil, percobaan, durasi, kecepatan = simulasi_brute_force(
      target_hash, charset_terpilih, max_panjang=len(password_target) + 1
  )

  print('=' * 55)
  print('                   HASIL SIMULASI')
  print('=' * 55)
  if hasil:
    print(f'Status             : BERHASIL DIBOBOL')
    print(f'Target Hash        : {target_hash[:32]}...')
    print(f'Password Ditemukan : {hasil}')
    print(f'Total Percobaan    : {percobaan:,} kombinasi')
    print(f'Waktu Pembobolan   : {durasi:.4f} detik')
    print(f'Kecepatan Mesin    : {kecepatan:,.0f} percobaan/detik')
  else:
    print(
        'Status             : GAGAL (Password tidak berada dalam ruang karakter'
        ' terpilih)'
    )
    print(f'Total Percobaan    : {percobaan:,} kombinasi')
    print(f'Waktu Eksekusi     : {durasi:.4f} detik')
  print('=' * 55)