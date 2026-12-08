def repartir(total, texto):
    try:
        personas = int(texto)
        return total /personas
    except ValueError as error:
        print(f"error al convertir '{texto}': {error}")
        return None

    except ZeroDivisionError:
        print("debe haber al menos una persona")
    return None


print("repartir(20, '50' ->", repartir (20, "5"))
print("repartir(20, '0' ->", repartir (20, "0"))
print("repartir(20, '5.5' ->", repartir (20, "5.5"))
