# File Generator

Generate files with random binary data.

## Usage

```bash
python3 file_gen.py <filename> <size>
```

## Examples

- `python3 file_gen.py document.pdf 10kb`
- `python3 file_gen.py data.json 5mb`
- `python3 file_gen.py backup.tar 1gb`
- `python3 file_gen.py myfile 100` (defaults to bytes)
- `python3 file_gen.py "folder/file.zip" 2.5gb` (creates nested directories)

## Features

- Supports size units: b, kb, mb, gb
- Supports decimal values (e.g., 2.6gb, 1.5mb)
- Preserves file extensions (e.g., .pdf, .md, .txt)
- Creates nested directories automatically
- Uses os.urandom for cryptographically secure random data
- Uses chunked writing for large files to avoid memory issues
