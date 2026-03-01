import ollama

# stream=True parametresi ile akışkan bir sohbet başlatıyoruz
akıskan_cevap = ollama.chat(
    model='llama3.2',
    messages=[
        {'role': 'user', 'content': 'Why is the ocean so salty?'}
    ],
    stream=True # Akış modunu aktif ettik!
)

print("Yapay Zeka Yanıtlıyor: ")

# Gelen veri parçalarını (chunk) anlık olarak yakalayıp ekrana basıyoruz
for chunk in akıskan_cevap:
    # flush=True ve end='' kullanarak kelimelerin alt alta değil, yan yana dizilmesini sağlıyoruz
    print(chunk['message']['content'], end='', flush=True)

print() # İşlem bitince terminalde düzenli durması için boş bir alt satır bırakıyoruz