from flask import Flask, request
import logging

app = Flask(__name__)

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s', datefmt='%Y-%m-%d %H:%M:%S')

@app.route('/api/notifications/send', methods=['POST'])
def send_notification():
    data = request.get_json()
    
    id_anggota = data.get('id_anggota')
    pesan = data.get('pesan')

    logging.info(f"🔔 [NOTIFIKASI TERKIRIM] Ke User ID {id_anggota}: {pesan}")

    return {
        "success": True,
        "message": "Notifikasi berhasil dicatat di sistem Python."
    }, 200

if __name__ == '__main__':
    app.run(port=8004, debug=True)