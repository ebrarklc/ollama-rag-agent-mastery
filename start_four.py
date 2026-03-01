import ollama
import os

# Çalışılan klasörü görmek için (kontrol amaçlı)
print("Çalışma dizini:", os.getcwd())

# Modelfile içeriği
modelfile_icerigi = """
FROM llama3.2
PARAMETER temperature 0.1
SYSTEM You are a very succinct and informative AI assistant.
"""

# Modelfile dosyasını bu scriptin olduğu klasöre yaz
script_dir = os.path.dirname(os.path.abspath(__file__))
modelfile_path = os.path.join(script_dir, "Modelfile")

with open(modelfile_path, "w", encoding="utf-8") as f:
    f.write(modelfile_icerigi)

print("Model oluşturuluyor, lütfen bekleyin...")

# Modeli oluştur
ollama.create(
    model="know-it-all",
    path=modelfile_path
)

print("Model başarıyla oluşturuldu!")

# Modeli test et
cevap = ollama.generate(
    model="know-it-all",
    prompt="Why is the ocean so salty?"
)

print("Her Şeyi Bilen Asistanın Cevabı:")
print(cevap["response"])

# İş bitince modeli sil
ollama.delete("know-it-all")
print("Model başarıyla silindi.")