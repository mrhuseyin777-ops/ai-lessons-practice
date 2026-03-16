from google import genai
from google.genai import types
from pydantic import BaseModel, ValidationError, ConfigDict
from typing import Literal, Dict, Any

TekerNovu = Literal["qis_tekeri", "yay_tekeri", "dord_fesil"]

class QisYoluSchema(BaseModel):
    model_config = ConfigDict(extra="forbid")
    temperatur: int
    qar_qalinligi: float
    teker_novu: TekerNovu

def qis_yolu_tehlukesizliyi_hesabla(
    temperatur: int,
    qar_qalinligi: float,
    teker_novu: TekerNovu,
) -> Dict[str, Any]:
    """
    LLM üçün sərt qayda:
    `teker_novu` yalnız bunlardan biri ola bilər:
    - "qis_tekeri"
    - "yay_tekeri"
    - "dord_fesil"
    """
    data = QisYoluSchema(
        temperatur=temperatur,
        qar_qalinligi=qar_qalinligi,
        teker_novu=teker_novu,
    )

    if data.temperatur < 0 and data.teker_novu == "yay_tekeri":
        return {"tehlukesizlik_bali": 1, "mesaj": "Sürüşmə təhlükəsi maksimumdur!"}

    risk = 0.0
    if data.temperatur < 0:
        risk += min(5.0, abs(data.temperatur) * 1.0)
    risk += min(5.0, data.qar_qalinligi / 2.0)

    if data.teker_novu == "qis_tekeri":
        risk -= 2.0
    elif data.teker_novu == "yay_tekeri":
        risk += 2.0

    bal = round(10 - risk)
    bal = max(1, min(10, bal))
    return {"tehlukesizlik_bali": bal, "mesaj": "Hesablandı."}


def main():
    # ✅ BURADA öz API key-ini yaz (dırnaqların içində)
    client = genai.Client(api_key="AIzaSyCW0DcRRTwITSRbUTDXZuNH9mFFromLS_s")

    prompt = "Sabah temperatur -2 dərəcə olacaq, 5 sm qar yağacaq. Maşınımda yay təkəridir. Yola çıxım?"

    cavab = client.models.generate_content(
        model="gemini-flash-latest",
        contents=prompt,
        config=types.GenerateContentConfig(
            tools=[qis_yolu_tehlukesizliyi_hesabla],
            tool_config=types.ToolConfig(
                function_calling_config=types.FunctionCallingConfig(
                    mode="ANY",
                    allowed_function_names=["qis_yolu_tehlukesizliyi_hesabla"],
                )
            ),
        ),
    )

    # ✅ SÜBUT: FunctionCall obyektini çap et
    if cavab.function_calls:
        tool_call = cavab.function_calls[0]
        print("=== FunctionCall sübutu ===")
        print("name:", tool_call.name)
        print("args:", tool_call.args)

        # (istəsən) validasiya + icra
        try:
            validated = QisYoluSchema(**tool_call.args)
            netice = qis_yolu_tehlukesizliyi_hesabla(
                temperatur=validated.temperatur,
                qar_qalinligi=validated.qar_qalinligi,
                teker_novu=validated.teker_novu,
            )
            print("=== Funksiya nəticəsi ===")
            print(netice)
        except ValidationError as e:
            print("Pydantic xətası:", e)

    else:
        print("Model tool çağırmadı, text qaytardı:")
        print(cavab.text)


if __name__ == "__main__":
    main()