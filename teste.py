from wifi_qrcode_generator.generator import wifi_qrcode
from PIL import Image 

# Nome da rede
ssid = ""

# Senha
password = ""

# Segurança
security = ""

# Cria QR Code com dado do wifi
qr = wifi_qrcode(
    ssid=ssid, # nome da rede
    hidden=False, 
    authentication_type=security, # tipo de segurança (WPA, WEP, ou sen senha)
    password=password # senha da rede wifi
) 

# Gera imagem do QR Code
img = qr.make_image()

# Salva arquivo PNG
img.save("wifi_qr.png")

# Abre imagem
img.show()