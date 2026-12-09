import os


def main():
    entry_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'entry.txt')
    if not os.path.isfile(entry_path):
        raise ValueError('entry.txt not found next to main.py')
    with open(entry_path, 'r', encoding='utf-8') as f:
        text = f.read().strip()
    if not text:
        raise ValueError('entry.txt is empty')
    if len(text) > 240:
        raise ValueError('entry exceeds 240 characters: %d' % len(text))
    sentence_count = text.count('.') + text.count('!') + text.count('?')
    if not (1 <= sentence_count <= 2):
        raise ValueError('entry must be 1-2 sentences, found %d' % sentence_count)
    if '$' not in text:
        raise ValueError('entry must contain a $ price level')
    if 'dead' not in text.lower():
        raise ValueError('entry must state an invalidation level')
    if any(ord(ch) < 32 and ch not in '\n\t\r' for ch in text):
        raise ValueError('entry contains control characters')
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, 'entry.txt'), 'w', encoding='utf-8') as f:
        f.write(text)
    print(text)


if __name__ == '__main__':
    main()
