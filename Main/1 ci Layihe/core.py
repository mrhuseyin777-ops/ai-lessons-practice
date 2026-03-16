from __future__ import annotations
from typing import List, Tuple, Dict, Set

# 1.4 (List, Tuple): (Məkan, Saat)
Place = Tuple[str, int]


def build_itinerary(city: str, days: int, places: List[Place], max_hours_per_day: int = 8) -> Dict[str, List[str]]:
    """
    1.6 (Funksiya): build_itinerary()

    1.2 (If/Else, Rule-Based):
      Günün toplam saatı 8-i keçirsə, yeni məkanı növbəti günə sal.

    1.3 (While, Iterative):
      Günlər bitənə qədər while dövrü ilə cədvəli doldur.

    1.5 (Dict, Set):
      Plan dict-də saxlanılır.
      Təkrar məkanlar set ilə bloklanır.
    """
    plan: Dict[str, List[str]] = {f"Gün {i}": [] for i in range(1, days + 1)}
    visited: Set[str] = set()

    day = 1
    i = 0

    while day <= days and i < len(places):
        day_key = f"Gün {day}"
        remaining = max_hours_per_day

        while i < len(places):
            place_name, hours = places[i]

            # 1.5 Set: eyni yerə iki dəfə getmə
            if place_name in visited:
                i += 1
                continue

            # 1.2 Rule: 8 saatı keçməsin
            if hours <= remaining:
                plan[day_key].append(f"{place_name} ({hours} saat)")
                visited.add(place_name)
                remaining -= hours
                i += 1
                if remaining == 0:
                    break
            else:
                # sığmırsa → növbəti günə keç
                break

        day += 1

    return plan


def export_itinerary_txt(city: str, days: int, plan: Dict[str, List[str]], path: str = "itinerary.txt") -> None:
    """1.7 (Fayllarla iş): planı itinerary.txt faylına yaz."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(f"Şəhər: {city}\n")
        f.write(f"Gün sayı: {days}\n")
        f.write("=" * 40 + "\n\n")
        for day, items in plan.items():
            f.write(f"{day}\n")
            if not items:
                f.write("  - (Boş)\n")
            else:
                for it in items:
                    f.write(f"  - {it}\n")
            f.write("\n")


def get_hidden_gems_gemini(city: str, api_key: str) -> str:
    """1.6 (Gemini API): şəhər üçün '3 gizli məkan' soruşur."""
    from google import genai

    client = genai.Client(api_key=api_key)
    prompt = (
        f"{city} şəhərində yerli əhalinin bildiyi 3 gizli məkanı sadala. "
        f"Hər biri 1 cümlə olsun."
    )
    resp = client.models.generate_content(model="gemini-flash-latest", contents=prompt)
    return resp.text or ""


def demo_places(city: str) -> List[Place]:
    """1.4 (Tuple list): şəhərə görə demo məkanlar."""
    c = city.strip().lower()

    if c in ["baki", "bakı"]:
        return [
            ("Qız Qalası", 2),
            ("Şirvanşahlar Sarayı", 3),
            ("Dənizkənarı Bulvar", 2),
            ("İçərişəhər gəzintisi", 2),
            ("Miniatür Kitab Muzeyi", 1),
            ("Nizami küçəsi", 2),
        ]

    if c in ["sumqayit", "sumqayıt"]:
        return [
            ("Sumqayıt Bulvarı", 2),
            ("Dəniz sahili gəzintisi", 2),
            ("Şəhər Parkı", 2),
            ("Muzey/Mədəniyyət evi", 2),
            ("Kafe zonası", 1),
        ]

    # Default
    return [
        ("Mərkəz gəzintisi", 2),
        ("Əsas muzey", 2),
        ("Park", 2),
        ("Tarixi məkan", 2),
        ("Yerəl bazar", 1),
    ]


def terminal_main() -> None:
    """1.1 (Input/Output): şəhər və gün sayını terminaldan alır."""
    city = input("Şəhər (məs: Bakı): ").strip()
    days = int(input("Gün sayı (məs: 3): ").strip())

    plan = build_itinerary(city, days, demo_places(city), max_hours_per_day=8)  # <-- düzəliş
    export_itinerary_txt(city, days, plan, path="itinerary.txt")

    print("✅ Plan hazırdır (itinerary.txt yaradıldı).")
    for d, items in plan.items():
        print(d, "->", items)


if __name__ == "__main__":
    terminal_main()