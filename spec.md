# Custom Columnar File Format Specification

## Endianness
- Little-endian

## Compression
- zlib

## Supported Data Types
- INT32  (1)
- FLOAT64 (2)
- STRING (3)

## File Layout
| Header | Column Blocks |

## Header Layout
1. Magic Number (4 bytes): b"CSTM"
2. Version (1 byte): 1
3. Number of Columns (4 bytes)
4. Number of Rows (8 bytes)

## Schema Section (per column)
- Column name length (2 bytes)
- Column name (UTF-8)
- Data type (1 byte)

## Column Metadata (per column)
- Offset (8 bytes)
- Compressed size (8 bytes)
- Uncompressed size (8 bytes)

## Column Data
- Each column stored as one compressed block
- STRING columns store:
  - concatenated UTF-8 bytes
  - offsets array (INT32)
