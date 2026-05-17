from flask import Flask, render_template, request, abort
import csv

app = Flask(__name__)

# ==========================================
# 1. DATABASE PROFIL WILAYAH (LENGKAP)
# ==========================================
PROFIL_WILAYAH = {
    'Bandung Raya': {'tipe': 'Metropolitan', 'kepadatan': 'Sangat Tinggi', 'lahan': 'Sempit', 'populasi': '8.8 Juta', 'luas': '3.500 km²', 'coords': [-6.9175, 107.6191], 'jalan': 'Sempit/Macet', 'deskripsi_geo': 'Kawasan aglomerasi padat meliputi Kota Bandung, Cimahi, dan sekitarnya.'},
    'Kota Bandung': {'tipe': 'Metropolitan', 'kepadatan': 'Sangat Tinggi', 'lahan': 'Sempit', 'populasi': '2.5 Juta', 'luas': '167 km²', 'coords': [-6.9147, 107.6098], 'jalan': 'Sempit/Macet', 'deskripsi_geo': 'Ibukota Provinsi, pusat jasa, pariwisata, dan pendidikan.'},
    'Kota Cimahi': {'tipe': 'Urban', 'kepadatan': 'Tinggi', 'lahan': 'Sangat Sempit', 'populasi': '560 Ribu', 'luas': '40 km²', 'coords': [-6.8723, 107.5421], 'jalan': 'Sempit', 'deskripsi_geo': 'Kota penyangga dengan kepadatan pemukiman tinggi.'},
    'Kota Bogor': {'tipe': 'Urban', 'kepadatan': 'Tinggi', 'lahan': 'Sempit', 'populasi': '1.1 Juta', 'luas': '118 km²', 'coords': [-6.5971, 106.8060], 'jalan': 'Macet', 'deskripsi_geo': 'Kota hujan dengan intensitas curah hujan tinggi.'},
    'Depok': {'tipe': 'Urban', 'kepadatan': 'Sangat Tinggi', 'lahan': 'Sempit', 'populasi': '2.1 Juta', 'luas': '200 km²', 'coords': [-6.4, 106.81861], 'jalan': 'Macet', 'deskripsi_geo': 'Kota penyangga Jakarta, dominasi area pemukiman dan kampus.'},
    'Kota Depok': {'tipe': 'Urban', 'kepadatan': 'Sangat Tinggi', 'lahan': 'Sempit', 'populasi': '2.1 Juta', 'luas': '200 km²', 'coords': [-6.4, 106.81861], 'jalan': 'Macet', 'deskripsi_geo': 'Kota penyangga Jakarta, dominasi area pemukiman dan kampus.'},
    'Kota Bekasi': {'tipe': 'Urban Industri', 'kepadatan': 'Sangat Tinggi', 'lahan': 'Sempit', 'populasi': '2.5 Juta', 'luas': '210 km²', 'coords': [-6.2383, 106.9756], 'jalan': 'Lebar/Macet', 'deskripsi_geo': 'Pusat industri, perdagangan, dan kaum komuter.'},
    'Kota Cirebon': {'tipe': 'Urban Pesisir', 'kepadatan': 'Tinggi', 'lahan': 'Sempit', 'populasi': '340 Ribu', 'luas': '37 km²', 'coords': [-6.7320, 108.5523], 'jalan': 'Sedang', 'deskripsi_geo': 'Kota pelabuhan dan wisata sejarah di pesisir utara.'},
    'Kota Sukabumi': {'tipe': 'Urban', 'kepadatan': 'Sedang', 'lahan': 'Sedang', 'populasi': '350 Ribu', 'luas': '48 km²', 'coords': [-6.9277, 106.9300], 'jalan': 'Sedang', 'deskripsi_geo': 'Pusat layanan jasa untuk wilayah selatan Jawa Barat.'},
    'Kota Tasikmalaya': {'tipe': 'Urban', 'kepadatan': 'Tinggi', 'lahan': 'Sedang', 'populasi': '730 Ribu', 'luas': '171 km²', 'coords': [-7.3196, 108.2207], 'jalan': 'Sedang', 'deskripsi_geo': 'Pusat perdagangan dan jasa di Priangan Timur.'},
    'Banjar': {'tipe': 'Semi-Urban', 'kepadatan': 'Sedang', 'lahan': 'Sedang', 'populasi': '185 Ribu', 'luas': '113 km²', 'coords': [-7.36996, 108.53209], 'jalan': 'Lancar', 'deskripsi_geo': 'Kota transit di perbatasan Jawa Tengah.'},
    'Kota Banjar': {'tipe': 'Semi-Urban', 'kepadatan': 'Sedang', 'lahan': 'Sedang', 'populasi': '185 Ribu', 'luas': '113 km²', 'coords': [-7.36996, 108.53209], 'jalan': 'Lancar', 'deskripsi_geo': 'Kota transit di perbatasan Jawa Tengah.'},
    'Bekasi': {'tipe': 'Industri', 'kepadatan': 'Tinggi', 'lahan': 'Sedang', 'populasi': '3.9 Juta', 'luas': '1.224 km²', 'coords': [-6.2416, 107.1264], 'jalan': 'Lebar', 'deskripsi_geo': 'Kawasan industri manufaktur terbesar di Asia Tenggara.'},
    'Karawang': {'tipe': 'Industri', 'kepadatan': 'Sedang', 'lahan': 'Luas', 'populasi': '2.5 Juta', 'luas': '1.652 km²', 'coords': [-6.3042, 107.3079], 'jalan': 'Lebar', 'deskripsi_geo': 'Lumbung padi nasional sekaligus kawasan industri otomotif.'},
    'Purwakarta': {'tipe': 'Industri', 'kepadatan': 'Sedang', 'lahan': 'Luas', 'populasi': '1 Juta', 'luas': '825 km²', 'coords': [-6.5561, 107.4421], 'jalan': 'Lancar', 'deskripsi_geo': 'Wilayah strategis dengan Waduk Jatiluhur.'},
    'Bogor': {'tipe': 'Semi-Urban', 'kepadatan': 'Tinggi', 'lahan': 'Luas', 'populasi': '5.5 Juta', 'luas': '2.710 km²', 'coords': [-6.4795, 106.8624], 'jalan': 'Macet', 'deskripsi_geo': 'Kabupaten dengan populasi terbanyak, penyangga ibukota.'},
    'Cianjur': {'tipe': 'Agrikultur', 'kepadatan': 'Rendah', 'lahan': 'Sangat Luas', 'populasi': '2.5 Juta', 'luas': '3.840 km²', 'coords': [-6.8166, 107.1354], 'jalan': 'Berkelok', 'deskripsi_geo': 'Penghasil beras Cianjur, kontur pegunungan dan perkebunan.'},
    'Garut': {'tipe': 'Agrikultur', 'kepadatan': 'Rendah', 'lahan': 'Sangat Luas', 'populasi': '2.6 Juta', 'luas': '3.074 km²', 'coords': [-7.2279, 107.9087], 'jalan': 'Berkelok', 'deskripsi_geo': 'Swiss van Java, dikelilingi pegunungan dan pertanian.'},
    'Sukabumi': {'tipe': 'Agrikultur', 'kepadatan': 'Rendah', 'lahan': 'Sangat Luas', 'populasi': '2.6 Juta', 'luas': '4.145 km²', 'coords': [-6.9880, 106.5568], 'jalan': 'Berkelok', 'deskripsi_geo': 'Kabupaten terluas di Jawa, memiliki pesisir dan pegunungan.'},
    'Tasikmalaya': {'tipe': 'Agrikultur', 'kepadatan': 'Rendah', 'lahan': 'Luas', 'populasi': '1.8 Juta', 'luas': '2.551 km²', 'coords': [-7.3506, 108.1075], 'jalan': 'Berkelok', 'deskripsi_geo': 'Pusat kerajinan, santri, dan pertanian.'},
    'Ciamis': {'tipe': 'Agrikultur', 'kepadatan': 'Rendah', 'lahan': 'Luas', 'populasi': '1.2 Juta', 'luas': '1.414 km²', 'coords': [-7.3274, 108.3540], 'jalan': 'Lancar', 'deskripsi_geo': 'Wilayah agraris dengan situs sejarah Galuh.'},
    'Kuningan': {'tipe': 'Agrikultur', 'kepadatan': 'Rendah', 'lahan': 'Luas', 'populasi': '1.1 Juta', 'luas': '1.110 km²', 'coords': [-6.9763, 108.4862], 'jalan': 'Berkelok', 'deskripsi_geo': 'Kaki Gunung Ciremai, pusat wisata alam dan konservasi air.'},
    'Majalengka': {'tipe': 'Berkembang', 'kepadatan': 'Sedang', 'lahan': 'Luas', 'populasi': '1.3 Juta', 'luas': '1.204 km²', 'coords': [-6.8368, 108.2263], 'jalan': 'Lancar', 'deskripsi_geo': 'Tuan rumah Bandara Kertajati, transisi agraris ke industri.'},
    'Sumedang': {'tipe': 'Semi-Agri', 'kepadatan': 'Sedang', 'lahan': 'Sedang', 'populasi': '1.15 Juta', 'luas': '1.518 km²', 'coords': [-6.8586, 107.9266], 'jalan': 'Berkelok', 'deskripsi_geo': 'Pusat pendidikan (Jatinangor) dan sejarah.'},
    'Indramayu': {'tipe': 'Pesisir/Agri', 'kepadatan': 'Sedang', 'lahan': 'Luas', 'populasi': '1.8 Juta', 'luas': '2.040 km²', 'coords': [-6.3275, 108.3249], 'jalan': 'Lancar', 'deskripsi_geo': 'Penghasil mangga, padi, dan minyak bumi.'},
    'Subang': {'tipe': 'Berkembang', 'kepadatan': 'Sedang', 'lahan': 'Luas', 'populasi': '1.6 Juta', 'luas': '2.051 km²', 'coords': [-6.5716, 107.7587], 'jalan': 'Lancar', 'deskripsi_geo': 'Penghasil nanas dan lokasi Pelabuhan Patimban.'},
    'Cirebon': {'tipe': 'Pesisir', 'kepadatan': 'Tinggi', 'lahan': 'Sedang', 'populasi': '2.3 Juta', 'luas': '984 km²', 'coords': [-6.7640, 108.4789], 'jalan': 'Lancar', 'deskripsi_geo': 'Pusat batik trusmi, keraton, dan perdagangan pantai utara.'},
    'Pangandaran': {'tipe': 'Wisata Pesisir', 'kepadatan': 'Rendah', 'lahan': 'Luas', 'populasi': '430 Ribu', 'luas': '1.010 km²', 'coords': [-7.7051, 108.4944], 'jalan': 'Lancar', 'deskripsi_geo': 'Destinasi wisata pantai utama Jawa Barat.'},
    'Bandung Barat': {'tipe': 'Semi-Urban', 'kepadatan': 'Sedang', 'lahan': 'Luas', 'populasi': '1.7 Juta', 'luas': '1.305 km²', 'coords': [-6.8427, 107.5028], 'jalan': 'Berkelok', 'deskripsi_geo': 'Kawasan Lembang (wisata) dan Padalarang (industri/transit).'},
}

DEFAULT_PROFILE = {
    'tipe': 'Umum', 'kepadatan': 'Sedang', 'lahan': 'Sedang', 'populasi': '-', 'luas': '-', 'coords': [-6.9175, 107.6191], 'jalan': 'Sedang', 'deskripsi_geo': 'Data spesifik wilayah ini belum tersedia di database.'
}

# ==========================================
# 2. DATABASE BENCHMARK NEGARA
# ==========================================
BENCHMARK_NEGARA = {
    'Korea Selatan': {'icon': '🇰🇷', 'spesialisasi': 'Sisa Makanan', 'deskripsi': 'Penerapan VBWF dan daur ulang makanan.', 'rates': {'Sisa Makanan': 0.95, 'Plastik': 0.70, 'Kertas/Karton': 0.85, 'Kayu/Ranting': 0.60, 'Logam': 0.90, 'Kain': 0.40, 'Karet/Kulit': 0.50, 'Kaca': 0.85, 'Residual Lainnya': 0.30}, 'judul_metode': 'Sistem RFID & Daur Ulang Makanan', 'konten_lengkap': "<p>Korea Selatan mewajibkan pemilahan sisa makanan secara ketat dengan denda tinggi. Teknologi RFID digunakan untuk menimbang sampah per individu.</p>", 'link_jurnal': '#', 'sumber': 'MOE Korea'},
    'Jerman': {'icon': '🇩🇪', 'spesialisasi': 'Kertas & Kemasan', 'deskripsi': 'Circular Economy & Green Dot.', 'rates': {'Sisa Makanan': 0.70, 'Plastik': 0.60, 'Kertas/Karton': 0.99, 'Kayu/Ranting': 0.80, 'Logam': 0.95, 'Kain': 0.75, 'Karet/Kulit': 0.70, 'Kaca': 0.90, 'Residual Lainnya': 0.40}, 'judul_metode': 'Green Dot System', 'konten_lengkap': "<p>Sistem Green Dot mengharuskan produsen bertanggung jawab atas kemasan produk mereka. Jerman memiliki tingkat daur ulang kertas tertinggi di dunia.</p>", 'link_jurnal': '#', 'sumber': 'BMUV Germany'},
    'Swedia': {'icon': '🇸🇪', 'spesialisasi': 'Waste-to-Energy', 'deskripsi': 'Zero Landfill Policy.', 'rates': {'Sisa Makanan': 0.75, 'Plastik': 0.95, 'Kertas/Karton': 0.90, 'Kayu/Ranting': 0.99, 'Logam': 0.90, 'Kain': 0.98, 'Karet/Kulit': 0.95, 'Kaca': 0.95, 'Residual Lainnya': 0.99}, 'judul_metode': 'Energy Recovery', 'konten_lengkap': "<p>Swedia mengimpor sampah dari negara lain untuk bahan bakar pembangkit listrik tenaga sampah (PLTSa) yang sangat bersih.</p>", 'link_jurnal': '#', 'sumber': 'Avfall Sverige'},
    'Jepang': {'icon': '🇯🇵', 'spesialisasi': 'Pemilahan Detail', 'deskripsi': 'Bunbetsu (Pemilahan Ketat).', 'rates': {'Sisa Makanan': 0.45, 'Plastik': 0.86, 'Kertas/Karton': 0.90, 'Kayu/Ranting': 0.80, 'Logam': 0.98, 'Kain': 0.70, 'Karet/Kulit': 0.90, 'Kaca': 0.96, 'Residual Lainnya': 0.60}, 'judul_metode': 'Bunbetsu', 'konten_lengkap': "<p>Budaya malu membuang sampah sembarangan dan jadwal pembuangan yang sangat spesifik untuk setiap jenis sampah.</p>", 'link_jurnal': '#', 'sumber': 'MOE Japan'},
    'Singapura': {'icon': '🇸🇬', 'spesialisasi': 'Insinerasi Modern', 'deskripsi': 'Reduksi Volume di Lahan Sempit.', 'rates': {'Sisa Makanan': 0.18, 'Plastik': 0.90, 'Kertas/Karton': 0.50, 'Kayu/Ranting': 0.70, 'Logam': 0.99, 'Kain': 0.90, 'Karet/Kulit': 0.90, 'Kaca': 0.15, 'Residual Lainnya': 0.95}, 'judul_metode': 'Waste-to-Energy', 'konten_lengkap': "<p>Karena lahan sempit, Singapura membakar sampah hingga volumenya berkurang 90%, abunya ditimbun di pulau buatan Semakau.</p>", 'link_jurnal': '#', 'sumber': 'NEA Singapore'},
    'Taiwan': {'icon': '🇹🇼', 'spesialisasi': 'Koleksi Mobile', 'deskripsi': 'Truk Sampah Musikal.', 'rates': {'Sisa Makanan': 0.75, 'Plastik': 0.80, 'Kertas/Karton': 0.85, 'Kayu/Ranting': 0.60, 'Logam': 0.88, 'Kain': 0.50, 'Karet/Kulit': 0.60, 'Kaca': 0.85, 'Residual Lainnya': 0.50}, 'judul_metode': 'Musical Truck', 'konten_lengkap': "<p>Truk sampah memutar musik klasik (Beethoven) untuk memanggil warga keluar rumah membawa sampah mereka sendiri.</p>", 'link_jurnal': '#', 'sumber': 'EPA Taiwan'},
    'Austria': {'icon': '🇦🇹', 'spesialisasi': 'Biogas Organik', 'deskripsi': 'Pengolahan Desentralisasi.', 'rates': {'Sisa Makanan': 0.92, 'Plastik': 0.55, 'Kertas/Karton': 0.85, 'Kayu/Ranting': 0.98, 'Logam': 0.70, 'Kain': 0.40, 'Karet/Kulit': 0.50, 'Kaca': 0.85, 'Residual Lainnya': 0.30}, 'judul_metode': 'Decentralized Biogas', 'konten_lengkap': "<p>Desa-desa pertanian di Austria mandiri energi dengan mengolah kotoran ternak dan sisa makanan menjadi biogas.</p>", 'link_jurnal': '#', 'sumber': 'EEA Europe'}
}

TEAM_MEMBERS = [
    {'id': 1, 'nama': 'Marzhal Qeianu Rafly', 'nim': 'NIM. 2407829', 'prodi': 'Fisika', 'fakultas': 'Fakultas Pendidikan Matematika dan Ilmu Pengetahuan Alam', 'univ': 'Universitas Pendidikan Indonesia', 'foto': '1.jpg'},
    {'id': 2, 'nama': 'Ade Septia Maulana', 'nim': 'NIM. 2402604', 'prodi': 'Fisika', 'fakultas': 'Fakultas Pendidikan Matematika dan Ilmu Pengetahuan Alam', 'univ': 'Universitas Pendidikan Indonesia', 'foto': '2.jpg'},
    {'id': 3, 'nama': 'Caca Aulia', 'nim': 'NIM. 2401083', 'prodi': 'Fisika', 'fakultas': 'Fakultas Pendidikan Matematika dan Ilmu Pengetahuan Alam', 'univ': 'Universitas Pendidikan Indonesia', 'foto': '3.jpg'},
    {'id': 4, 'nama': 'Rainta Allaia', 'nim': 'NIM. 2405322', 'prodi': 'Fisika', 'fakultas': 'Fakultas Pendidikan Matematika dan Ilmu Pengetahuan Alam', 'univ': 'Universitas Pendidikan Indonesia', 'foto': '4.jpg'},
    {'id': 5, 'nama': 'Eka Fitritul Uyun', 'nim': 'NIM. 2402510', 'prodi': 'Fisika', 'fakultas': 'Fakultas Pendidikan Matematika dan Ilmu Pengetahuan Alam', 'univ': 'Universitas Pendidikan Indonesia', 'foto': '5.jpg'}
]

def load_data():
    data = []
    try:
        with open('Sampah_Jawa_Barat(1).csv', newline='', encoding='utf-8-sig') as file:
            reader = csv.DictReader(file, delimiter=';')
            for row in reader:
                data.append(row)
    except FileNotFoundError:
        print("ERROR: File CSV tidak ditemukan.")
    return data

DATA = load_data()

def parse_indo_number(num_str):
    try:
        return float(num_str.replace(',', '.'))
    except (ValueError, AttributeError):
        return 0.0

def get_contextual_advice(profil, jenis, negara_nama):
    """Membuat kalimat saran berdasarkan kondisi kota + jenis sampah"""
    saran = ""
    
    if profil['kepadatan'] in ['Sangat Tinggi', 'Tinggi']:
        if profil['jalan'] in ['Sempit', 'Macet', 'Sempit/Macet']:
            if jenis == 'Sisa Makanan':
                saran = f"Kondisi jalan sempit menghambat truk besar. Adopsi metode {negara_nama} dengan unit pengomposan komunal di level RW atau Smart Bin RFID."
            elif jenis == 'Plastik':
                saran = f"Gunakan sistem 'Bank Sampah Mobile' (Pickup Kecil) ala {negara_nama} agar tidak menumpuk di gang sempit padat penduduk."
            else:
                saran = f"Lakukan penjemputan terjadwal malam hari (Night Collection) seperti di {negara_nama} untuk menghindari kemacetan parah."
        else: 
            saran = f"Manfaatkan kepadatan tinggi untuk efisiensi koleksi massal menggunakan truk compactor modern standar {negara_nama}."
    
    elif profil['lahan'] in ['Luas', 'Sangat Luas'] or profil['tipe'] == 'Agrikultur':
        if jenis == 'Sisa Makanan' or jenis == 'Kayu/Ranting':
            saran = f"Karena lahan luas, bangun fasilitas Biogas/Kompos Skala Besar terpusat seperti di {negara_nama}. Hasilnya untuk pupuk pertanian lokal."
        elif jenis == 'Plastik':
            saran = f"Bangun Pusat Daur Ulang (Recycling Center) terpadu di pinggiran kota menggunakan teknologi {negara_nama}."
        else:
            saran = f"Manfaatkan lahan bekas tambang/kosong untuk fasilitas Sanitary Landfill atau Waste-to-Energy standar {negara_nama}."
            
    else:
        saran = f"Terapkan regulasi pemilahan sampah {negara_nama} di tingkat rumah tangga untuk meningkatkan efisiensi daur ulang {jenis}."

    return saran

# --- ROUTING ---
@app.route('/')
def index(): return render_template('index.html')

@app.route('/edukasi')
def edukasi(): return render_template('edukasi.html')

@app.route('/kamus')
def kamus(): return render_template('kamus.html')

@app.route('/simulasi') # Kalkulator Beban Warga (TPS)
def simulasi(): return render_template('simulasi.html')

@app.route('/simulasi_sampah_keluarga') # Kalkulator RT (Detail 40 Barang)
def simulasi_sampah_keluarga(): return render_template('simulasi_sampah_keluarga.html')

@app.route('/anggota')
def anggota(): return render_template('anggota.html', members=TEAM_MEMBERS)

@app.route('/kalkulator') # Kalkulator Kota (Pemerintah)
def kalkulator(): return render_template('kalkulator.html', data=DATA, negara_list=BENCHMARK_NEGARA)

@app.route('/metode/<nama_negara>')
def metode_detail(nama_negara):
    negara_data = BENCHMARK_NEGARA.get(nama_negara)
    if not negara_data: abort(404) 
    return render_template('metode.html', nama=nama_negara, info=negara_data)

@app.route('/hitung', methods=['POST'])
def hitung():
    wilayah = request.form['wilayah']
    nama_negara_pilihan = request.form['negara'] 

    selected_row = next((row for row in DATA if row['Wilayah'] == wilayah), None)
    if not selected_row: return render_template('kalkulator.html', data=DATA, negara_list=BENCHMARK_NEGARA)

    profil_kota = PROFIL_WILAYAH.get(wilayah, DEFAULT_PROFILE)
    profil_pilihan = BENCHMARK_NEGARA.get(nama_negara_pilihan, {})
    rates_pilihan = profil_pilihan.get('rates', {})
    
    rincian_sampah = []
    analisis_sampah = {} 
    total_awal_val = 0
    total_sisa_val = 0
    ignored = ['Wilayah', 'Total Sampah Per Wilayah', 'Dekomposabel (Ton)', 'Non Dekomposabel (Ton)']

    for key, value in selected_row.items():
        if key not in ignored:
            jenis = key.replace(' (Ton)', '')
            val = parse_indo_number(value)
            analisis_sampah[jenis] = val
            red = rates_pilihan.get(jenis, 0.0)
            sisa = val * (1 - red)
            total_awal_val += val
            total_sisa_val += sisa
            
            bar_color = "bg-danger"
            if red >= 0.8: bar_color = "bg-success"
            elif red >= 0.5: bar_color = "bg-warning"
            
            rincian_sampah.append({
                'jenis': jenis, 
                'rate_persen': int(red*100), 
                'awal': "{:,.2f}".format(val), 
                'sisa': "{:,.2f}".format(sisa), 
                'awal_raw': val, 
                'sisa_raw': sisa,
                'bar_color': bar_color
            })

    # HYBRID STRATEGY
    sorted_waste = sorted(analisis_sampah.items(), key=lambda x: x[1], reverse=True)[:3]
    hybrid_recommendation = []
    
    for waste_type, amount in sorted_waste:
        best_country = None
        highest_rate = -1
        for n_name, n_info in BENCHMARK_NEGARA.items():
            if n_info['rates'].get(waste_type, 0) > highest_rate:
                highest_rate = n_info['rates'][waste_type]
                best_country = n_name
        
        saran_pintar = get_contextual_advice(profil_kota, waste_type, best_country)
        
        hybrid_recommendation.append({
            'sampah': waste_type,
            'jumlah': "{:,.2f}".format(amount),
            'negara_nama': best_country,
            'negara_icon': BENCHMARK_NEGARA[best_country]['icon'],
            'saran_kontekstual': saran_pintar,
            'metode': BENCHMARK_NEGARA[best_country]['judul_metode']
        })

    infra_warning = ""
    syarat = profil_pilihan.get('syarat_infra', {})
    if syarat.get('kepadatan', 'Any') != 'Any' and profil_kota.get('kepadatan') not in syarat['kepadatan']:
        infra_warning = f"Peringatan: Metode {nama_negara_pilihan} kurang cocok untuk kepadatan {profil_kota.get('kepadatan')}."

    hasil = {
        'wilayah': wilayah, 'profil_kota': profil_kota, 'negara': nama_negara_pilihan,
        'icon_negara': profil_pilihan['icon'], 'infra_warning': infra_warning,
        'total_awal': "{:,.2f}".format(total_awal_val), 'total_sisa': "{:,.2f}".format(total_sisa_val),
        'persen_reduksi_total': int(((total_awal_val - total_sisa_val) / total_awal_val) * 100) if total_awal_val > 0 else 0,
        'rincian': rincian_sampah,
        'hybrid_strategy': hybrid_recommendation,
        'rekomendasi': {'best_negara': hybrid_recommendation[0]['negara_nama'], 'icon': hybrid_recommendation[0]['negara_icon'], 'alasan_utama': ["Dominasi sampah " + hybrid_recommendation[0]['sampah']]}
    }

    return render_template('kalkulator.html', data=DATA, negara_list=BENCHMARK_NEGARA, hasil=hasil)

if __name__ == '__main__':
    app.run(debug=True)