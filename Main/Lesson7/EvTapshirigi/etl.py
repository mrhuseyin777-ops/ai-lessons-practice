import json
from datetime import datetime

#json → JSON sətirini Python obyektinə çevirmək üçün (json.loads, json.dumps)
#datetime → log faylında vaxt stampı yazmaq üçün

RAW_PATH = "raw_data.jsonl"
CLEAN_PATH = "clean_data.jsonl"
LOG_PATH = "system.log"

#raw_data.jsonl → xam data (içində xətalı sətir var)
#clean_data.jsonl → yalnız düzgün sətirlər buraya yazılacaq
#system.log → hər sətirin aqibəti buraya yazılacaq

def read_jsonl(path: str):
    """JSONL faylını yaddaşı doldurmadan sətir-sətir oxuyan generator."""
    with open(path, "r", encoding="utf-8") as f:
        for line_no, line in enumerate(f, start=1):
            line = line.strip()
            if not line:
                continue
            yield line_no, line

#Bu funksiya:
#faylı açır
#enumerate(..., start=1) ilə həm sətir nömrəsini, həm mətnini alır
#boş sətirləri keçir (continue)
#yield ilə hər dəfə bir sətir qaytarır
#✅ Nəticə: Fayl bütöv RAM-ə yüklənmir, sətir-sətir işləyir.


def log_line(fp, level: str, message: str) -> None:
    ts = datetime.now().isoformat(timespec="seconds")
    fp.write(f"[{level}] {ts} {message}\n")


def main() -> None:
    # append mode istənilib — hər run-da fayllar böyüyəcək
    with open(CLEAN_PATH, "a", encoding="utf-8") as clean_fp, open(LOG_PATH, "a", encoding="utf-8") as log_fp:
        for line_no, raw in read_jsonl(RAW_PATH):
            try:
                obj = json.loads(raw)

                cand_id = obj.get("id", f"line-{line_no}")

                # experience_years int olmalıdır (try/except yolu)
                exp = obj.get("experience_years")
                exp_int = int(exp)  # "iki" burada ValueError verəcək

                # təmizlənmiş dəyəri obyektə yaz (istəsən)
                obj["experience_years"] = exp_int


                clean_fp.write(json.dumps(obj, ensure_ascii=False) + "\n")
                log_line(log_fp, "INFO", f"ID {cand_id} uğurludur")

#sətir JSON deyil → ERROR log
#continue → skip edib növbəti sətrə keçir

            except (json.JSONDecodeError,) as e:
                log_line(log_fp, "ERROR", f"Line {line_no} xətalıdır - JSON oxunmadı: {e}")
                continue
            except (TypeError, ValueError) as e:
                # TypeError:xətalıları skip et” şərti də buradadır.

                try:
                    cand_id = obj.get("id", f"line-{line_no}")  # obj parse olunmayıbsa NameError ola bilər
                except Exception:
                    cand_id = f"line-{line_no}"
                log_line(log_fp, "ERROR", f"ID {cand_id} xətalıdır - təcrübə ili rəqəm deyil ({e})")
                continue


if __name__ == "__main__":
    main()