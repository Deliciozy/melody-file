# melody_utils.py

def load_melodies(path: str) -> list[list[str]]:
    """
    Read melodies from a file and return a list of note lists.
    Each line in the file is treated as one melody, with notes separated by spaces.
    """
    melodies = []
    try:
        with open(path, "r") as f:
            for line in f:
                line = line.strip()
                if line:  # 忽略空行
                    notes = line.split()
                    melodies.append(notes)
        return melodies
    except FileNotFoundError:
        print(f"File not found: {path}")
        print("Please make sure the dataset file exists.")
        return []

def save_melodies(melodies: list[list[str]], path: str) -> None:
    """
    Save a list of melodies to a file, one melody per line.
    Each melody is a list of notes, joined by spaces.
    """
    with open(path, "w") as f:
        for melody in melodies:
            f.write(" ".join(melody) + "\n")
