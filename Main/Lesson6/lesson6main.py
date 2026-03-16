# import google.genai as genai
from google import genai
from google.genai import types
from pydantic import BaseModel, ValidationError, ConfigDict


# 1. Pydantic Sxemi (Qəti gömrük məntəqəsi)
class SatisHesabati(BaseModel):
    model_config = ConfigDict(extra='forbid')
    ay: str
    valyuta: str = "AZN"


def satis_hesabatini_getir(ay: str, valyuta: str = "AZN") -> dict:
    print(f"\n[BACKEND] Baza sorğulanır: Ay={ay}, Valyuta={valyuta}...")
    return {"status": "uğurlu", "ay": ay, "toplam_satis": 45000, "valyuta": valyuta}


# client = genai.Client(api_key="AIzaSyAUTf36rAD47iybd_CSqmzDKm7trpDgqVI") #Ramin muellim
client = genai.Client(api_key="AIzaSyCLi5tZVNsdQbawD_BCOPOvH0zm-D9Ehhg") # Huseyn bey

istifadeci_suali = "Verilmiş ay, yəni Fevral ayı üçün satış hesabatını verə bilərsən? Valyuta USD olsun."
print(f"İstifadəçi: {istifadeci_suali}")

cavab = client.models.generate_content(
    model='gemini-flash-latest',
    # model='gemini-2.0-flash',
    contents=istifadeci_suali,
    config=types.GenerateContentConfig(
        tools=[satis_hesabatini_getir],
        tool_config=types.ToolConfig(
            function_calling_config=types.FunctionCallingConfig(
                mode="ANY",
                allowed_function_names=["satis_hesabatini_getir"]
            )
        )
    )
)

# 5. Modelin qərarının yoxlanılması (Yeni SDK-də 'function_calls' istifadə edilir)
if cavab.function_calls:
    for tool_call in cavab.function_calls:
        funksiya_adi = tool_call.name
        arqumentler = tool_call.args

        print(f"\n[LLM QƏRARI] Model '{funksiya_adi}' funksiyasını çağırmaq istəyir.")
        print(f"[LLM ARQUMENTLƏRİ] {arqumentler}")

        # 6. Pydantic ilə Validasiya
        try:
            tesdiqlenmis_melumat = SatisHesabati(**arqumentler)
            print("\n[VƏZİYYƏT] Məlumat validasiyadan uğurla keçdi! Xəta yoxdur.")

            # 7. Funksiyanın İcra Edilməsi
            yekun_netice = satis_hesabatini_getir(
                ay=tesdiqlenmis_melumat.ay,
                valyuta=tesdiqlenmis_melumat.valyuta
            )
            print(f"\n[FUNKSİYA NƏTİCƏSİ] {yekun_netice}")

        except ValidationError as e:
            print("\n[XƏTA] Modelin göndərdiyi məlumat sxemə uyğun deyil!")
            print(e)
else:
    print("\n[LLM CAVABI] Model funksiya çağırmadı, birbaşa mətn qaytardı:")
    print(cavab.text)


def yoxlanis_et(yas):
    if yas < 18:
        return "giris qadagandir!"
    return "Xos Gelmisiniz!"

print(yoxlanis_et(16))
print(yoxlanis_et(25))

25
sistem_statusu = "Aktiv"  # Global dəyişən (Hər yerdən əlçatandır)

def melumat_yenile():
    istifadeci_adi = "Admin"  # Local dəyişən (Yalnız bu funksiya daxilində mövcuddur)
    print(f"Sistem: {sistem_statusu}, İstifadəçi: {istifadeci_adi}")

melumat_yenile()

# print(istifadeci_adi) # Əgər bu sətri işlətsəniz, "NameError" xətası alacaqsınız, çünki dəyişən kənarda mövcud deyil.

# Standart Python funksiyası (LLM üçün zəifdir, çünki məlumat tipləri naməlumdur)


# def hava_durumunu_getir(seher_adi):
#     pass
#
#
# # AI Mühəndisliyi standartlarına uyğun funksiya (Type Hinting ilə)
# def hava_durumunu_getir(seher_adi: str, dərəcə_tipi: str = "celsius") -> dict:
#     # Model artıq bilir ki, seher_adi mətn (string) olmalıdır,
#     # və funksiya yekunda lüğət (dictionary) qaytaracaq.
#
#     # Mock backend əməliyyatı
#     return {"seher": seher_adi, "temperatur": 22, "tip": dərəcə_tipi}