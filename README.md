# Custom Columnar File Format

## Overview
This project implements a simplified columnar binary file format inspired by analytical storage formats like Parquet and ORC.  
The goal is to understand how columnar storage, compression, metadata, and selective column reads work at a low level.

The format stores each column as a separate compressed block and uses metadata stored in the file header to enable efficient random access and column pruning.

---

## Features
- Columnar storage layout
- Binary file format with explicit schema
- zlib compression for each column block
- Supports INT32, FLOAT64, and UTF-8 STRING data types
- Selective column reads without scanning the entire file
- Round-trip CSV → custom format → CSV conversion

---

## Project Structure
