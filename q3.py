def prepare_key(keyword: str):
    keyword = keyword.upper().replace("J", "I")
    seen = set()
    key_matrix = []

    for ch in keyword:
        if ch not in seen and ch.isalpha():
            seen.add(ch)
            key_matrix.append(ch)

    for ch in "ABCDEFGHIKLMNOPQRSTUVWXYZ":  # j excluded
        if ch not in seen:
            seen.add(ch)
            key_matrix.append(ch)

    matrix = [key_matrix[i:i + 5] for i in range(0, 25, 5)]
    return matrix

def find_position(matrix, char):
    for row in range(5):
        for col in range(5):
            if matrix[row][col] == char:
                return row, col
    return None


def preprocess_plaintext(plaintext: str):
    text = plaintext.upper().replace("J", "I")
    text = "".join(ch for ch in text if ch.isalpha())

    digraphs = []
    i = 0
    while i < len(text):
        a = text[i]
        b = ""
        if i + 1 < len(text):
            b = text[i + 1]
            if a == b:  # same letter pair
                b = "X"
                i += 1
            else:
                i += 2
        else:
            b = "X"
            i += 1
        digraphs.append((a, b))

    return digraphs


def encrypt_digraph(matrix, a, b):
    row_a, col_a = find_position(matrix, a)
    row_b, col_b = find_position(matrix, b)

    if row_a == row_b:
        return (matrix[row_a][(col_a + 1) % 5],
                matrix[row_b][(col_b + 1) % 5])

    elif col_a == col_b:
        return (matrix[(row_a + 1) % 5][col_a],
                matrix[(row_b + 1) % 5][col_b])

    else:
        return (matrix[row_a][col_b],
                matrix[row_b][col_a])


def playfair_encrypt(keyword: str, plaintext: str):
    matrix = prepare_key(keyword)
    digraphs = preprocess_plaintext(plaintext)

    ciphertext = ""
    for a, b in digraphs:
        x, y = encrypt_digraph(matrix, a, b)
        ciphertext += x + y

    return ciphertext, matrix

if __name__ == "__main__":
    tests = [
        ("MONARCHY", "INSTRUMENTS"),
        ("BALLOON", "BALLOON"),
        ("MONARCHY", "JIGGLE"),
    ]

    for keyword, text in tests:
        cipher, matrix = playfair_encrypt(keyword, text)
        print(f"Keyword: {keyword}")
        for row in matrix:
            print(" ".join(row))
        print(f"Plaintext: {text}")
        print(f"Ciphertext: {cipher}")
        print("-" * 40)

    print("Enter a keyword: ")
    keyword = input()
    print("Enter a text: ")
    text = input()
    cipher, matrix = playfair_encrypt(keyword, text)
    print(f"Keyword: {keyword}")
    for row in matrix:
        print(" ".join(row))
    print(f"Plaintext: {text}")
    print(f"Ciphertext: {cipher}")
    print("-" * 40)