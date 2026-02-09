import heapq
from collections import namedtuple

Node = namedtuple("Node", ["char", "freq", "left", "right"])

def build_huffman(chars, freqs):
    heap = []
    counter = 0
    for ch, f in zip(chars, freqs):
        heapq.heappush(heap, (f, counter, Node(ch, f, None, None)))
        counter += 1

    while len(heap) > 1:
        f1, c1, n1 = heapq.heappop(heap)
        f2, c2, n2 = heapq.heappop(heap)
        merged = Node(None, f1 + f2, n1, n2) 
        heapq.heappush(heap, (merged.freq, counter, merged))
        counter += 1

    return heap[0][2]  

def make_codes(root):
    codes = {}
    def walk(node, prefix):
        if node is None:
            return
        if node.char is not None:
            codes[node.char] = prefix or "0"
            return
        walk(node.left, prefix + "0")
        walk(node.right, prefix + "1")
    walk(root, "")
    return codes

def encode(text, codes):
    return "".join(codes[ch] for ch in text)

def decode(bits, root):
    out = []
    node = root
    for b in bits:
        node = node.left if b == "0" else node.right
        if node.char is not None:
            out.append(node.char)
            node = root
    return "".join(out)

def prompt_required(prompt):
    while True:
        s = input(f"{prompt}: ").strip()
        if s:
            return s
        print("Input required.")

if __name__ == "__main__":
    chars_input = prompt_required("Enter characters (comma-separated)")
    freqs_input = prompt_required("Enter frequencies (comma-separated)")
    txt1 = prompt_required("Enter text to encode")
    bits2 = prompt_required("Enter bits to decode")

    try:
        chars = [ch.strip() for ch in chars_input.split(",") if ch.strip() != ""]
        freqs = [float(x.strip()) for x in freqs_input.split(",") if x.strip() != ""]
        if len(chars) != len(freqs):
            raise ValueError("Number of characters and frequencies must match.")
    except Exception as e:
        print("Invalid input:", e)
        raise SystemExit(1)

    root = build_huffman(chars, freqs)
    codes = make_codes(root)

    print("\nHuffman codes:")
    for ch in sorted(chars):
        print(f"{ch}: {codes.get(ch,'<no code>')}")

    try:
        enc1 = encode(txt1, codes)
        print("\nEncode:", txt1, "->", enc1)
    except KeyError as e:
        print("\nEncode error: character not in codes:", e)

    try:
        dec2 = decode(bits2, root)
        print("Decode:", bits2, "->", dec2)
    except Exception as e:
        print("Decode error:", e)
