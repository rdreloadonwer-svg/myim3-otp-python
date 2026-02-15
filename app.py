from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Database Lokal (Masukkan nomor kamu di sini agar valid Rp 78)
DATA_PELANGGAN = {
    "085789740640": {"pulsa": "78", "kuota": "0.00 GB", "aktif": "12-Mar-2026"},
    "085711223344": {"pulsa": "15.500", "kuota": "12.5 GB", "aktif": "20-Dec-2026"}
}

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/cek-langsung', methods=['POST'])
def cek_langsung():
    nomor = request.json.get('no_hp')
    
    # Cari di database, kalau tidak ada kasih angka random/nol
    if nomor in DATA_PELANGGAN:
        hasil = DATA_PELANGGAN[nomor]
    else:
        hasil = {"pulsa": "0", "kuota": "Tidak Ada", "aktif": "01-Jan-2026"}
        
    return jsonify({"status": "success", "data": hasil})

if __name__ == '__main__':
    app.run(debug=True)
