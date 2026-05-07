import random

letters = ["A", "C", "G", "T"]


def generate_sequence(length: int) -> str:
    """Zwraca losową sekwencję DNA o zadanej długości."""
    seq = ""
    for i in range(length):
        seq = seq + random.choice(letters)
    return seq


def calculate_stats(sequence: str) -> dict:
    """Zwraca słownik ze statystykami sekwencji."""
    result = {}

    result["A"] = sequence.count("A") / len(sequence) * 100
    result["C"] = sequence.count("C") / len(sequence) * 100
    result["G"] = sequence.count("G") / len(sequence) * 100
    result["T"] = sequence.count("T") / len(sequence) * 100
    result["GC"] = (sequence.count("G") + sequence.count("C")) / len(sequence) * 100

    return result


def insert_name(sequence: str, name: str) -> str:
    """Wstawia imię w losową pozycję sekwencji."""
    p = random.randint(0, len(sequence) - 1)
    return sequence[:p] + name.lower() + sequence[p:]


def format_fasta(seq_id: str, description: str, sequence: str, line_width: int = 80) -> str:
    """Zwraca sformatowany rekord FASTA jako string."""
    text = ">" + seq_id

    if description != "":
        text = text + " " + description

    text = text + "\n"

    i = 0
    while i < len(sequence):
        text = text + sequence[i:i + line_width] + "\n"
        i = i + line_width

    return text


def validate_positive_int(prompt: str, min_val: int = 1, max_val: int = 100_000) -> int:
    """Pobiera od użytkownika liczbę całkowitą z podanego zakresu."""
    ok = False

    while not ok:
        x = input(prompt)

        try:
            x = int(x)

            if x < min_val or x > max_val:
                print("Błąd: zła liczba")
            else:
                ok = True

        except:
            print("Błąd: to nie jest liczba")

    return x




