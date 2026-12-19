from dotenv import load_dotenv     # .env dosyasını okuyan araç
from google import genai           # Gemini ile konuşan araç
from google.genai import types     # ayarlar için

load_dotenv()            # .env içindeki anahtarı yükle
client = genai.Client()  # Gemini'ye bağlan (anahtarı kendisi bulur)

response = client.models.generate_content(
    model="gemini-3.7-flash",
    contents="Dövlət Proqramı üçün magistraturada minimum ÜOMG neçədir və müsahibənin keçid balı neçədir?",
    config=types.GenerateContentConfig(
        system_instruction="Sən təhsil məsləhətçisisən. Qısa və dəqiq cavab ver.",
    ),
)
print("Sual göndərilir, gözləyin...")
print(response.text)   # cevabı ekrana yaz
print(response.candidates[0].finish_reason)