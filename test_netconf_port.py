import socket

target_ip = '192.168.1.1'
target_port = 830

# Atur timeout
socket.setdefaulttimeout(3) 

try:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect((target_ip, target_port))
    print(f"✅ Koneksi ke {target_ip}:{target_port} berhasil.")
    s.close()
except socket.error as e:
    print(f"❌ Koneksi gagal ke {target_ip}:{target_port}. Error: {e}")