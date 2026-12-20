def main():
    e = 0.02  # calcule de l'erreur à 10*e

    L = float(input("Donnez la valeur de L : "))
    I = float(input("Donnez la valeur de I : "))
    deltatL = float(input("Donnez la valeur de deltatL : "))

    E = I - deltatL - L + e / 2

    # قيم مبدئية للمتغيرات الناقصة من الصورة حتى لا يتوقف الجدول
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
