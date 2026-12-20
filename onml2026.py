import os


def main():
    e = 0.02  # calcule de l'erreur à 10*e

    # يقرأ القيم من متغيرات البيئة إن وُجدت، وإلا يستخدم قيماً افتراضية
    L = float(os.getenv("L", "1.0"))
    I = float(os.getenv("I", "2.0"))
    deltatL = float(os.getenv("deltatL", "0.1"))

    E = I - deltatL - L + e / 2

    Ec = None
    EMT = None
    obs = ""

    row = {
        "L": L,
        "I": I,
        "deltatL": deltatL,
        "E": E,
        "Ec": Ec,
        "EMT": EMT,
        "obs": obs,
    }

    headers = list(row.keys())
    values = [str(row[h]) for h in headers]

    print("\n--- Tableau (T) ---")
    print(" | ".join(headers))
    print("-" * 55)
    print(" | ".join(values))


if __name__ == "__main__":
    main()
