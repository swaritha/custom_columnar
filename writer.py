import csv
import struct
import zlib

TYPE_INT32 = 1
TYPE_FLOAT64 = 2
TYPE_STRING = 3

def write_custom(csv_file, out_file, schema):
    with open(csv_file, newline='') as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    num_rows = len(rows)
    columns = {col: [] for col in schema}

    for row in rows:
        for col in schema:
            columns[col].append(row[col])

    with open(out_file, "wb") as f:
        # ---- HEADER PLACEHOLDER ----
        f.write(b"CSTM")                     # Magic
        f.write(struct.pack("<B", 1))        # Version
        f.write(struct.pack("<I", len(schema)))
        f.write(struct.pack("<Q", num_rows))

        # ---- SCHEMA ----
        for col, dtype in schema.items():
            f.write(struct.pack("<H", len(col)))
            f.write(col.encode("utf-8"))
            f.write(struct.pack("<B", dtype))

        metadata_pos = f.tell()
        f.write(b"\x00" * (len(schema) * 24))  # metadata placeholder

        offsets = []
        blocks = []

        # ---- WRITE COLUMNS ----
        for col, dtype in schema.items():
            raw = b""

            if dtype == TYPE_INT32:
                raw = b"".join(struct.pack("<i", int(v)) for v in columns[col])

            elif dtype == TYPE_FLOAT64:
                raw = b"".join(struct.pack("<d", float(v)) for v in columns[col])

            elif dtype == TYPE_STRING:
                data = b""
                offs = []
                cur = 0
                for v in columns[col]:
                    b = v.encode("utf-8")
                    data += b
                    cur += len(b)
                    offs.append(cur)
                raw = data + b"".join(struct.pack("<i", o) for o in offs)

            compressed = zlib.compress(raw)
            offsets.append((f.tell(), len(compressed), len(raw)))
            f.write(compressed)

        # ---- WRITE METADATA ----
        f.seek(metadata_pos)
        for off, csize, usize in offsets:
            f.write(struct.pack("<QQQ", off, csize, usize))
