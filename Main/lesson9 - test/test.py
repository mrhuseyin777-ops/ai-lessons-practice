import requests
import time


def call_llm_api(prompt, max_retries=3):
    api_url = "https://api.fake-llm-provider.com/v1/completions"
    headers = {"Authorization": "Bearer YOUR_API_KEY"}
    payload = {"prompt": prompt, "max_tokens": 100}

    for attempt in range(max_retries):
        try:
            print(f"[Cəhd {attempt + 1}] LLM-ə müraciət edilir...")

            # timeout=10 saniyədən çox çəkərsə xəta atır
            response = requests.post(api_url, json=payload, headers=headers, timeout=10)

            # HTTP xətalarını (404, 500, 429) tutmaq üçün
            response.raise_for_status()

            # Əgər bura gəldisə, deməli xəta yoxdur
            return response.json()["choices"][0]["text"]

        except requests.exceptions.Timeout:
            print("Xəbərdarlıq: API cavab vermədi (Timeout).")
            time.sleep(2 ** attempt)  # Exponential Backoff (Gözləmə müddətini eksponensial artırmaq)

        except requests.exceptions.HTTPError as e:
            if response.status_code == 429:
                print("Xəbərdarlıq: Rate Limit aşıldı. 5 saniyə gözlənilir...")
                time.sleep(5)
            else:
                print(f"Kritik API xətası: {e}")
                break  # Digər HTTP xətalarında təkrar cəhdin mənası yoxdur

        except Exception as e:
            print(f"Sistem xətası: Gözlənilməz problem yarandı - {e}")
            break

    return "Sistem hal-hazırda cavab verə bilmir. Zəhmət olmasa daha sonra təkrar cəhd edin."


# Tətbiqi
cavab = call_llm_api("Kvant kompüterləri nədir?")