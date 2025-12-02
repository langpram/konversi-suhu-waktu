# modul_suhu.py
def konversi_suhu(nilai, asal, tujuan):
    """
    Nilai: float
    Asal/tujuan: "Celsius", "Fahrenheit", "Kelvin"
    Return: int jika bilangan bulat, atau float dibulatkan 4 desimal
    """
    # ke Celsius dulu
    if asal == "Celsius":
        c = nilai
    elif asal == "Fahrenheit":
        c = (nilai - 32) * 5/9
    elif asal == "Kelvin":
        c = nilai - 273.15
    else:
        return None

    # Celsius -> tujuan
    if tujuan == "Celsius":
        hasil = c
    elif tujuan == "Fahrenheit":
        hasil = (c * 9/5) + 32
    elif tujuan == "Kelvin":
        hasil = c + 273.15
    else:
        return None

    if isinstance(hasil, float) and hasil.is_integer():
        return int(hasil)
    if isinstance(hasil, float):
        return round(hasil, 4)
    return hasil
