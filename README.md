# 555 Sankei Catalog

Cross-reference database linking 555 Sankei parts to Toyota OEM numbers via VIN/OEM lookup.

## Features

- **VIN Lookup** - Input VIN → Get all compatible 555 parts with OEM numbers
- **OEM Cross-Reference** - Input OEM part number → Find 555 equivalent
- **555 Part Search** - Input 555 part number → Get OEM numbers and vehicle compatibility

## Supported Part Categories

| 555 Prefix | Category | OEM Pattern |
|------------|----------|-------------|
| SE-xxx | Tie Rod End | 45046/45047-xxxxx |
| SR-xxx | Rack End | 45503-xxxxx |
| SB-xxx | Ball Joint | 43330-xxxxx |
| SL-xxx | Stabilizer Link | 48820-xxxxx |
| SA-xxx | Suspension Arm | Control arms |

## Installation

```bash
# Using pipx (recommended)
pipx install sankei-catalog

# Using pip
pip install sankei-catalog

# From source
git clone https://github.com/phamminhphuc/555-sankei-catalog.git
cd 555-sankei-catalog
uv pip install -e .
```

## Usage

```bash
# Lookup parts by VIN
sankei vin-lookup MHFCB8GS2H0516776

# Find 555 equivalent for OEM part
sankei oem-search 45046-09810

# Get OEM numbers for 555 part
sankei 555-search SE-A121

# Show version
sankei version
```

## Development

```bash
# Install dev dependencies
make dev

# Run linting
make lint

# Run tests with coverage
make test-cov

# Run all checks
make check
```

## Data Sources

- [Sankei 555 Catalog](http://www.sankei-555.com/) - Official 555 parts database
- [ToyoDIY](https://www.toyodiy.com/) - Toyota OEM parts reference

## License

[MIT](LICENSE) - See LICENSE file for details.
