import requests
import json

# Ollama'nın çalıştığı adres ve API uç noktası
url = "http://localhost:11434/api/generate"

# Göndereceğimiz JSON verisi (Payload)
data = {
    "model": "llama3.2",
    "prompt": "Tell me a short story and make it funny.",
    "stream": True # Cevabı kelime kelime akıtarak almak istiyoruz
}

# POST isteğini gönderiyoruz
response = requests.post(url, json=data, stream=True)

# İstek başarılıysa (HTTP 200 OK) cevabı işlemeye başla
if response.status_code == 200:
    for line in response.iter_lines():
        if line:
            # Gelen her satırı çöz (decode) ve JSON'a çevir
            decoded_line = line.decode('utf-8')
            response_json = json.loads(decoded_line)
            
            # Sadece üretilen metni (response key'ini) ekrana yazdır
            # end="" ile alt satıra geçmesini engelliyoruz ki kelimeler yan yana dizilsin
            print(response_json.get("response", ""), end="", flush=True)
else:
    print(f"Hata oluştu! Durum Kodu: {response.status_code}")