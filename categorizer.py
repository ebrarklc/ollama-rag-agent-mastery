import ollama
import os

# Kullanacağımız modeli tanımlıyoruz
MODEL_ADI = 'llama3.2'

# Dosya yollarını (paths) belirliyoruz
input_path = 'data/grocery_list.txt'
output_path = 'data/categorized_grocery_list.txt'

# 1. Adım: Dosyanın var olup olmadığını kontrol et
if not os.path.exists(input_path):
    print("Hata: Girdi dosyası bulunamadı!")
    exit()

# 2. Adım: Karışık listeyi dosyadan oku
with open(input_path, 'r', encoding='utf-8') as f:
    items = f.read().strip()

# 3. Adım: Yapay Zeka için Promt (İstem) Mühendisliği
# Modele tam olarak ne yapması gerektiğini detaylıca anlatıyoruz
prompt = f"""
Sen alışveriş eşyalarını kategorize eden ve sıralayan uzman bir asistansın.
Aşağıda karışık bir alışveriş listesi bulunmaktadır:
{items}

Lütfen şu talimatları sırasıyla uygula:
1. Bu ürünleri uygun kategorilere ayır (Örn: Manav, Süt Ürünleri, Kasap, Fırın, Atıştırmalık vb.)
2. Her kategorinin içindeki ürünleri alfabetik sıraya göre diz.
3. Sonucu net, düzenli ve madde işaretleri kullanarak listele.
"""

# 4. Adım: Veriyi Ollama'ya gönder ve cevabı al
print("Yapay zeka listeyi düzenliyor, lütfen bekleyin...")
try:
    response = ollama.generate(
        model=MODEL_ADI,
        prompt=prompt
    )
    kategorize_edilmis_liste = response['response']
except Exception as e:
    print(f"Model çalıştırılırken bir hata oluştu: {e}")
    exit()

# Sonucu hem ekrana yazdır hem de yeni bir dosyaya kaydet
print("\n--- DÜZENLENMİŞ LİSTE ---\n")
print(kategorize_edilmis_liste)

with open(output_path, 'w', encoding='utf-8') as f:
    f.write(kategorize_edilmis_liste)

print(f"\nBaşarılı! Düzenlenmiş liste '{output_path}' konumuna kaydedildi.")