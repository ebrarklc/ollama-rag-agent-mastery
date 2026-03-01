import ollama

# Generate ile tekil bir istek atıyoruz
res = ollama.generate(
    model='llama3.2',
    prompt='Bana sadece 3 kelimelik komik bir cümle kur.'
)

# Gelen cevabı ekrana yazdır (generate metodunda anahtar kelime 'response'dur)
print(res['response'])