#!/usr/bin/env python3
import argparse
import os

def parse_size(size_str):
    size_str = size_str.strip().lower()
    if size_str.endswith('kb'):
        return int(float(size_str[:-2]) * 1024)
    elif size_str.endswith('mb'):
        return int(float(size_str[:-2]) * 1024 * 1024)
    elif size_str.endswith('gb'):
        return int(float(size_str[:-2]) * 1024 * 1024 * 1024)
    elif size_str.endswith('b'):
        return int(float(size_str[:-1]))
    else:
        return int(float(size_str))

def generate_random_data(filename, size_bytes):
    chunk_size = 1024 * 1024
    remaining = size_bytes
    
    os.makedirs(os.path.dirname(filename) or '.', exist_ok=True)
    
    with open(filename, 'wb') as f:
        while remaining > 0:
            current_chunk = min(chunk_size, remaining)
            f.write(os.urandom(current_chunk))
            remaining -= current_chunk

def main():
    parser = argparse.ArgumentParser(description='Generate files with random data')
    parser.add_argument('filename', help='Name of the file to create')
    parser.add_argument('size', help='Size (e.g., 10kb, 5mb, 1gb)')
    
    args = parser.parse_args()
    
    filename = args.filename
    base, ext = os.path.splitext(filename)
    if not ext:
        ext = '.bin'
    
    size_bytes = parse_size(args.size)
    
    print(f'Generating {filename} with size {args.size} ({size_bytes} bytes)...')
    
    generate_random_data(filename, size_bytes)
    
    actual_size = os.path.getsize(filename)
    print(f'Created {filename}: {actual_size} bytes')

if __name__ == '__main__':
    main()