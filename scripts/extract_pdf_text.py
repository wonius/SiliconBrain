import zlib
import re
import sys

def extract_pdf_text(pdf_path):
    with open(pdf_path, 'rb') as f:
        content = f.read()

    all_text = []
    start = 0
    while True:
        stream_start = content.find(b'stream', start)
        if stream_start == -1:
            break
        stream_start += 6
        if content[stream_start:stream_start+2] == b'\r\n':
            stream_start += 2
        elif content[stream_start:stream_start+1] == b'\n':
            stream_start += 1

        stream_end = content.find(b'endstream', stream_start)
        if stream_end == -1:
            break

        stream_data = content[stream_start:stream_end]
        try:
            decompressed = zlib.decompress(stream_data).decode('latin-1')
            # Extract TJ content - pattern: [(text)number(text)number...]TJ
            tj_matches = re.findall(r'\[([^\]]+)\]\s*TJ', decompressed)
            for match in tj_matches:
                # Find all parentheses groups and numbers
                parts = re.split(r'(-?\d+\.?\d*)', match)
                line = ''
                for part in parts:
                    part = part.strip()
                    if not part:
                        continue
                    if part.startswith('(') and part.endswith(')'):
                        # Text content - clean escapes
                        inner = part[1:-1]
                        inner = inner.replace('\\(', '\x01').replace('\\)', '\x02')
                        inner = inner.replace('\x01', '(').replace('\x02', ')')
                        inner = inner.replace('\\n', ' ').replace('\\t', ' ').replace('\\r', ' ')
                        line += inner
                    elif part and part[0].isdigit() or (part and part[0] == '-'):
                        # Number - skip for text extraction
                        continue
                if line.strip():
                    all_text.append(line)
        except Exception as e:
            pass
        start = stream_end
    return all_text

def clean_text(line):
    """Clean up extracted text."""
    # Add spaces between words that were merged
    # This is a simple heuristic - words in PDFs sometimes run together
    import re
    # Insert space before capital letters that follow lowercase (CamelCase)
    line = re.sub(r'([a-z])([A-Z])', r'\1 \2', line)
    # Insert space after common suffixes
    line = re.sub(r'(ing|ion|tion|ed|ly|er|est|ment|ness|ful|less|ous|ive|able|ible)([A-Z])', r'\1 \2', line)
    # Clean up multiple spaces
    line = re.sub(r'\s+', ' ', line)
    return line.strip()

def extract_all(pdf_path, output_path=None):
    """Extract text and optionally save to file."""
    lines = extract_pdf_text(pdf_path)
    cleaned_lines = [clean_text(line) for line in lines if clean_text(line)]

    if output_path:
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(f'# Extracted from: {pdf_path}\n')
            f.write(f'# Lines extracted: {len(lines)}\n\n')
            for line in cleaned_lines:
                f.write(line + '\n')
        print(f'Saved {len(cleaned_lines)} lines to {output_path}')

    return cleaned_lines

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('Usage: python extract_pdf_text.py <pdf_path> [output_path]')
        sys.exit(1)

    pdf_path = sys.argv[1]
    output_path = sys.argv[2] if len(sys.argv) > 2 else None

    if output_path:
        extract_all(pdf_path, output_path)
    else:
        lines = extract_pdf_text(pdf_path)
        print(f'Extracted {len(lines)} text lines from {pdf_path}')
        print('---')
        for line in lines[:80]:
            cleaned = clean_text(line)
            if cleaned:
                print(cleaned)
