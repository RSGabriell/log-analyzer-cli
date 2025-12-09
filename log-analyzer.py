import os


def read_log_file(path: str):
    """
    Citește toate liniile din fișierul de log.
    Returnează o listă de stringuri (liniile).
    """
    if not os.path.isfile(path):
        print("❌ Fișierul nu există sau calea este invalidă.")
        return []

    try:
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            lines = f.readlines()
        print(f"📄 Am citit {len(lines)} linii din log.")
        return lines
    except Exception as e:
        print(f"❌ Eroare la citirea fișierului: {e}")
        return []




def count_levels(lines):
    """
    Numără câte linii conțin cuvintele: ERROR, WARNING, INFO.
    """
    counts = {
        "ERROR": 0,
        "WARNING": 0,
        "INFO": 0
    }

    for line in lines:
        upper_line = line.upper()
        if "ERROR" in upper_line:
            counts["ERROR"] += 1
        if "WARNING" in upper_line:
            counts["WARNING"] += 1
        if "INFO" in upper_line:
            counts["INFO"] += 1

    return counts


def filter_by_level(lines, level: str):
    """
    Returnează doar liniile care conțin level (ex: ERROR).
    """
    level = level.upper()
    filtered = [line for line in lines if level in line.upper()]
    return filtered



def search_keyword(lines, keyword: str):
    """
    Returnează liniile care conțin keyword (case-insensitive).
    """
    keyword = keyword.lower()
    result = [line for line in lines if keyword in line.lower()]
    return result

def tail_lines(lines, n: int = 50):
    """
    Returnează ultimele n linii din log.
    """
    if n <= 0:
        return []
    return lines[-n:]


def main_menu(lines):
    if not lines:
        print("❌ Nu există linii de analizat (fișierul este gol sau nu a putut fi citit).")
        return

    while True:
        print("\n=== Log Analyzer CLI ===")
        print("1. Statistici ERROR / WARNING / INFO")
        print("2. Afișează doar liniile cu un anumit nivel (ERROR/WARNING/INFO)")
        print("3. Caută după cuvânt cheie")
        print("4. Afișează ultimele N linii (tail)")
        print("5. Ieșire")

        choice = input("Alege o opțiune (1-5): ").strip()

        if choice == "1":
            counts = count_levels(lines)
            print("\n=== Statistici nivele log ===")
            for level, value in counts.items():
                print(f"{level}: {value}")
        elif choice == "2":
            level = input("Introduce nivelul (ERROR / WARNING / INFO): ").strip()
            filtered = filter_by_level(lines, level)
            print(f"\n=== Linii care conțin {level.upper()} (total {len(filtered)}) ===")
            for line in filtered[:200]:
                print(line.rstrip())
            if len(filtered) > 200:
                print(f"... (au fost afișate primele 200 din {len(filtered)} linii)")
        elif choice == "3":
            keyword = input("Introdu cuvântul cheie pentru căutare: ").strip()
            result = search_keyword(lines, keyword)
            print(f"\n=== Linii care conțin '{keyword}' (total {len(result)}) ===")
            for line in result[:200]:
                print(line.rstrip())
            if len(result) > 200:
                print(f"... (au fost afișate primele 200 din {len(result)} linii)")
        elif choice == "4":
            n_str = input("Câte linii vrei să vezi de la final? (N): ").strip()
            if n_str.isdigit():
                n = int(n_str)
                last_lines = tail_lines(lines, n)
                print(f"\n=== Ultimele {len(last_lines)} linii ===")
                for line in last_lines:
                    print(line.rstrip())
            else:
                print("⚠️ N invalid.")
        elif choice == "5":
            print("👋 Ieșire din Log Analyzer CLI.")
            break
        else:
            print("⚠️ Opțiune invalidă, încearcă din nou.")


if __name__ == "__main__":
    log_path = input("Introdu calea fișierului de log: ").strip()
    lines = read_log_file(log_path)

    if lines:
        main_menu(lines)
