# modul_waktu.py
def konversi_waktu(nilai, asal, tujuan, genepin=False):
    """
    Konversi satuan waktu antar Detik, Menit, Jam, dan Hari
    
    Args:
        nilai: float - Nilai yang akan dikonversi
        asal: str - Satuan asal ("Detik", "Menit", "Jam", "Hari")
        tujuan: str - Satuan tujuan ("Detik", "Menit", "Jam", "Hari")
        genepin: bool - True untuk bulatkan ke bilangan bulat terdekat
    
    Returns:
        int jika bilangan bulat, float (4 desimal) jika pecahan, None jika error
    """
    # Konversi ke detik dulu
    satuan_ke_detik = {
        "Detik": 1,
        "Menit": 60,
        "Jam": 3600,
        "Hari": 86400
    }
    
    # Validasi input
    if asal not in satuan_ke_detik or tujuan not in satuan_ke_detik:
        return None
    
    try:
        # Konversi: asal -> detik -> tujuan
        detik = float(nilai) * satuan_ke_detik[asal]
        hasil = detik / satuan_ke_detik[tujuan]
        
        # Genepin kalau diminta
        if genepin:
            return round(hasil)
        
        # Cek apakah hasil adalah bilangan bulat (dengan toleransi floating point)
        if abs(hasil - round(hasil)) < 1e-9:
            return int(round(hasil))
        
        # Return dengan 4 desimal untuk bilangan pecahan
        return round(hasil, 4)
    
    except (ValueError, TypeError):
        return None


# Test case buat verifikasi:
if __name__ == "__main__":
    print("Test tanpa genepin:")
    print(f"86400 detik = {konversi_waktu(86400, 'Detik', 'Hari')} hari")  # 1
    print(f"86407 detik = {konversi_waktu(86407, 'Detik', 'Hari')} hari")  # 1.0001
    print(f"130000 detik = {konversi_waktu(130000, 'Detik', 'Hari')} hari") # 1.5046
    
    print("\nTest dengan genepin=True:")
    print(f"86407 detik = {konversi_waktu(86407, 'Detik', 'Hari', genepin=True)} hari")  # 1
    print(f"130000 detik = {konversi_waktu(130000, 'Detik', 'Hari', genepin=True)} hari") # 2
    print(f"43200 detik = {konversi_waktu(43200, 'Detik', 'Hari', genepin=True)} hari")  # 0
    
    print("\nTest konversi lainnya:")
    print(f"2 Hari = {konversi_waktu(2, 'Hari', 'Jam')} jam")  # 48
    print(f"1.5 Jam = {konversi_waktu(1.5, 'Jam', 'Menit')} menit")  # 90
    print(f"90 Menit = {konversi_waktu(90, 'Menit', 'Jam')} jam")  # 1.5 -> Tapi karena 1.5 bukan integer, hasilnya 1.5