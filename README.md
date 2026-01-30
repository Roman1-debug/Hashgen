# hashgen

```
 ██╗  ██╗ █████╗ ███████╗██╗  ██╗ ██████╗ ███████╗███╗   ██╗
 ██║  ██║██╔══██╗██╔════╝██║  ██║██╔════╝ ██╔════╝████╗  ██║
 ███████║███████║███████╗███████║██║  ███╗█████╗  ██╔██╗ ██║
 ██╔══██║██╔══██║╚════██║██╔══██║██║   ██║██╔══╝  ██║╚██╗██║
 ██║  ██║██║  ██║███████║██║  ██║╚██████╔╝███████╗██║ ╚████║
 ╚═╝  ╚═╝╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝ ╚═════╝ ╚══════╝╚═╝  ╚═══╝
```

**Multi-Algorithm Hash Generator**

A professional hash generation tool designed for cybersecurity professionals. Generate cryptographic hashes using multiple algorithms (MD5, SHA1, SHA256, SHA512) for files and text.

## Features

- 🔐 **Multiple Algorithms**: MD5, SHA1, SHA256, SHA512
- 📁 **File & Text Hashing**: Hash files of any size or text strings
- 🎨 **Beautiful Output**: Rich, colored terminal output with tables
- ⚡ **Fast Processing**: Efficient chunked file reading for large files
- 📊 **Multiple Formats**: Output as human-readable text or JSON
- 🔧 **Batch Processing**: Generate all hashes at once with `--all` flag
- 🛡️ **Professional**: Designed to look and feel like real security tools
- 📝 **Verbose Mode**: Detailed output for analysis
- 🤫 **Quiet Mode**: Minimal output for scripting

## Installation

### Method 1: Using pipx (Recommended)

**pipx** installs Python CLI tools in isolated environments, preventing conflicts.

```bash
# Install pipx (if not already installed)
sudo apt install pipx        # Debian/Ubuntu/Kali
brew install pipx            # macOS

# Ensure pipx is in PATH
pipx ensurepath

# Install hashgen
git clone https://github.com/Roman1-debug/hashgen.git
cd hashgen
pipx install .
```

### Method 2: From Source (Virtual Environment)

```bash
# Clone the repository
git clone https://github.com/Roman1-debug/hashgen.git
cd hashgen

# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate

# Install
pip install .

# Use (while venv is active)
hashgen --version
```

### Requirements

- Python 3.8 or higher
- rich >= 13.0.0

## Usage

### Text Hashing

```bash
# Hash text with SHA256 (default)
hashgen -t "Hello World"

# Hash from stdin
echo "Hello World" | hashgen

# Hash with specific algorithm
hashgen -t "Secret message" -a md5
hashgen -t "Data" -a sha512

# Generate all hashes at once
hashgen -t "Important data" --all
```

### File Hashing

```bash
# Hash file with SHA256 (default)
hashgen -f document.pdf

# Hash with specific algorithm
hashgen -f image.jpg -a md5

# Generate all hashes for a file
hashgen -f archive.zip --all

# Hash large files (efficient chunked reading)
hashgen -f large_video.mp4 --all
```

### Output Formats

```bash
# Human-readable output (default)
hashgen -f file.txt --all

# JSON output for scripting
hashgen -f file.txt --all -o json

# Quiet mode (no banner)
hashgen -f file.txt -q
```

## Command-Line Options

```
usage: hashgen [-h] [--version] [-t TEXT | -f FILE] 
               [-a {md5,sha1,sha256,sha512}] [--all] 
               [-o {text,json}] [-v] [-q]

optional arguments:
  -h, --help            show this help message and exit
  --version             show program's version number and exit
  -t TEXT, --text TEXT  Text to hash
  -f FILE, --file FILE  File to hash
  -a {md5,sha1,sha256,sha512}, --algorithm {md5,sha1,sha256,sha512}
                        Hash algorithm [default: sha256]
  --all                 Generate hashes with all algorithms
  -o {text,json}, --output {text,json}
                        Output format [default: text]
  -v, --verbose         Verbose output
  -q, --quiet           Quiet mode (no banner)
```

## Supported Algorithms

| Algorithm | Output Length | Use Case |
|-----------|--------------|----------|
| MD5 | 128 bits (32 hex chars) | Legacy compatibility, checksums |
| SHA1 | 160 bits (40 hex chars) | Legacy systems, Git commits |
| SHA256 | 256 bits (64 hex chars) | Modern security, integrity checks |
| SHA512 | 512 bits (128 hex chars) | High security, large data |

**Note**: MD5 and SHA1 are cryptographically broken for security purposes but still useful for checksums and compatibility.

## Output Examples

### Single Algorithm (Text)
```
✓ Hash generated successfully!
Algorithm: SHA256
Input Length: 11 bytes

╭────────── SHA256 Hash ──────────╮
│ a591a6d40bf420404a011733cfb7b190 │
│ d62c65bf0bcda32b57b277d9ad9f146e │
╰─────────────────────────────────╯
```

### All Algorithms (File)
```
✓ File hashed successfully!
File: document.pdf
Size: 2.45 MB

╭────────────┬──────────────────────────────────────────────────────────────╮
│ Algorithm  │ Hash Value                                                   │
├────────────┼──────────────────────────────────────────────────────────────┤
│ MD5        │ 5d41402abc4b2a76b9719d911017c592                             │
│ SHA1       │ aaf4c61ddcc5e8a2dabede0f3b482cd9aea9434d                     │
│ SHA256     │ 2c26b46b68ffc68ff99b453c1d30413413422d706483bfa0f98a5e886266e7ae │
│ SHA512     │ f7fbba6e0636f890e56fbbf3283e524c6fa3204ae298382d624741d0dc6638326e │
│            │ 282c41be5e4254d8820772c5518a2c5a8c0c7f7eda19594a7eb539453e1ed7      │
╰────────────┴──────────────────────────────────────────────────────────────╯
```

### JSON Output
```json
{
  "success": true,
  "results": {
    "md5": {
      "hash_value": "5d41402abc4b2a76b9719d911017c592",
      "input_type": "text",
      "input_length": 5
    },
    "sha256": {
      "hash_value": "2c26b46b68ffc68ff99b453c1d30413413422d706483bfa0f98a5e886266e7ae",
      "input_type": "text",
      "input_length": 5
    }
  }
}
```

## Development

### Project Structure

```
hashgen/
├── hashgen/
│   ├── __init__.py      # Package metadata
│   ├── cli.py           # CLI interface
│   └── core.py          # Hash generation engine
├── requirements.txt     # Dependencies
├── setup.py            # Installation script
├── README.md           # This file
├── LICENSE             # MIT License
└── .gitignore          # Git ignore rules
```

### Testing

```bash
# Test text hashing
hashgen -t "test" --all

# Test file hashing
hashgen -f README.md --all

# Test JSON output
hashgen -t "test" --all -o json

# Test stdin
echo "Hello" | hashgen --all
```

## Use Cases

- **File Integrity**: Verify file integrity and detect tampering
- **Forensics**: Generate file hashes for digital forensics
- **Malware Analysis**: Hash suspicious files for comparison
- **Data Deduplication**: Identify duplicate files
- **Password Storage**: Generate password hashes (use SHA256/SHA512)
- **Checksums**: Verify download integrity
- **Git Commits**: Understand Git's SHA1 hashing

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Author

**Roman**
- GitHub: [@Roman1-debug](https://github.com/Roman1-debug)

## Contributing

Contributions, issues, and feature requests are welcome!

## Show Your Support

Give a ⭐️ if this project helped you!

---

**Note**: This tool is designed for legitimate security research and system administration. Always ensure you have permission before hashing files you don't own.
