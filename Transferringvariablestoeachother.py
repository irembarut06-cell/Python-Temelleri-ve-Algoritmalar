kullanici_mac = "00:11:22:33:44:55"
sahte_mac = "AA:BB:CC:DD:EE:FF"

# Tek satırda değerleri birbirine aktarma (Takas)
kullanici_mac, sahte_mac = sahte_mac, kullanici_mac

print(kullanici_mac)  # Çıktı: "AA:BB:CC:DD:EE:FF"
print(sahte_mac)      # Çıktı: "00:11:22:33:44:55"
