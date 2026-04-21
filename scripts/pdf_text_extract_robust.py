"""
Robust PDF text extractor that handles malformed PDFs.
Extracts raw streams and attempts to decode text content.
"""
import zlib
import re
import sys
import struct

def extract_raw_streams(pdf_path):
    """Extract all compressed streams from PDF without relying on xref."""
    with open(pdf_path, 'rb') as f:
        content = f.read()

    streams = []
    # Find all stream...endstream pairs
    pos = 0
    while True:
        # Find stream start
        start = content.find(b'stream', pos)
        if start == -1:
            break

        # Skip past 'stream' and any whitespace
        start += 6
        while start < len(content) and content[start] in (ord('\n'), ord('\r'), ord(' ')):
            start += 1

        # Find endstream
        end = content.find(b'endstream', start)
        if end == -1:
            break

        stream_data = content[start:end]

        # Try to decompress
        try:
            dec = zlib.decompress(stream_data)
            streams.append(('zlib', dec))
        except:
            # Try raw
            streams.append(('raw', stream_data))

        pos = end + 9

    return streams

def extract_text_from_stream(data):
    """Extract readable text from decompressed stream data."""
    text_parts = []

    # Try to decode as text
    try:
        text = data.decode('utf-8', errors='ignore')
        if any(c.isalpha() for c in text):
            return text
    except:
        pass

    try:
        text = data.decode('latin-1', errors='ignore')
    except:
        return ''

    # Pattern 1: TJ operator with text
    tj_pattern = re.compile(r'\[([^\]]+)\]\s*TJ', re.DOTALL)
    for match in tj_pattern.finditer(text):
        content = match.group(1)
        parts = re.split(r'(-?\d+\.?\d*)', content)
        line = ''
        for p in parts:
            p = p.strip()
            if not p:
                continue
            if p.startswith('(') and p.endswith(')'):
                inner = p[1:-1]
                inner = inner.replace('\\(', '\x01').replace('\\)', '\x02')
                inner = inner.replace('\\n', ' ').replace('\\r', ' ')
                inner = inner.replace('\x01', '(').replace('\x02', ')')
                line += inner
        if line.strip():
            text_parts.append(line)

    # Pattern 2: Text between BT and ET
    bt_et_pattern = re.compile(r'BT\s*(.*?)\s*ET', re.DOTALL)
    for match in bt_et_pattern.finditer(text):
        content = match.group(1)
        # Extract Tj and TJ operators
        tj_matches = re.findall(r'\(([^)]*)\)\s*T[jJ]', content)
        for m in tj_matches:
            cleaned = m.replace('\\(', '(').replace('\\)', ')').replace('\\n', ' ')
            if cleaned.strip():
                text_parts.append(cleaned)

    return '\n'.join(text_parts)

def clean_text(text):
    """Clean up extracted text."""
    # Add spaces between CamelCase
    text = re.sub(r'([a-z])([A-Z])', r'\1 \2', text)
    # Add spaces after suffixes
    text = re.sub(r'(ing|ion|tion|ed|ly|er|est|ment|ness|ful|less|ous|ive|able|ible)([A-Z])', r'\1 \2', text)
    # Clean multiple spaces
    text = re.sub(r'\s+', ' ', text)
    return text.strip()

def extract_pdf_text(pdf_path):
    """Main extraction function."""
    streams = extract_raw_streams(pdf_path)

    all_lines = []
    for compression, data in streams:
        text = extract_text_from_stream(data)
        if text:
            lines = text.split('\n')
            for line in lines:
                cleaned = clean_text(line)
                if cleaned and len(cleaned) > 3:
                    all_lines.append(cleaned)

    # Remove duplicates while preserving order
    seen = set()
    unique_lines = []
    for line in all_lines:
        if line not in seen:
            seen.add(line)
            unique_lines.append(line)

    return unique_lines

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('Usage: python pdf_text_extract_robust.py <pdf_path> [output_path]')
        sys.exit(1)

    pdf_path = sys.argv[1]
    output_path = sys.argv[2] if len(sys.argv) > 2 else None

    print(f'Extracting text from: {pdf_path}')
    lines = extract_pdf_text(pdf_path)

    if output_path:
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(f'# Extracted from: {pdf_path}\n')
            f.write(f'# Lines: {len(lines)}\n\n')
            for line in lines:
                f.write(line + '\n')
        print(f'Saved {len(lines)} lines to {output_path}')
    else:
        print(f'Extracted {len(lines)} lines')
        print('---')
        for line in lines[:100]:
            print(line)
