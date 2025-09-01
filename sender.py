import serial, time
from LoRaRF import SX126x

# Setup GPS UART (ttyAMA0 for Raspberry Pi GPIO pins)
gps = serial.Serial("/dev/ttyAMA0", baudrate=9600, timeout=0.5)

# Setup LoRa
LoRa = SX126x(serial_num="/dev/ttyS0", freq=868E6, bw=125E3, sf=7, cr=5)
LoRa.begin()

def get_gps_data():
    line = gps.readline().decode("utf-8", errors="ignore")
    if line.startswith("$GPGGA") or line.startswith("$GPRMC"):
        return line.strip()
    return None

while True:
    gps_data = get_gps_data()
    if gps_data:
        print("Sending:", gps_data)
        LoRa.send(bytes(gps_data, "utf-8"))
    time.sleep(1)
