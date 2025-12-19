import struct
import zlib

TYPE_INT32 = 1
TYPE_FLOAT64 = 2
TYPE_STRING = 3

def read_custom(file_path, columns=None):
    with open(file_path, "rb") as f:
        magic = f.read(4)
        if magic != b"CSTM":
            raise ValueError("Invalid file")

        version = struct.unpack("<B", f.read(1))[0]
        num_cols = struct.unpack("<I", f.read(4))[0]
        num_rows = struct.unpack("<Q", f.read(8))[0]

        schema = []
        for _ in range(num_cols):
            name_len = struct.unpack("<H", f.read(2))[0]
            name = f.read(name_len).decode()
            dtype = struct.unpack("<B", f.read(1))[0]
            schema.append((name, dtype))

        metadata = []
        for _ in range(num_cols):
            metadata.append(struct.unpack("<QQQ", f.read(24)))

        result = {}
        for i, (name, dtype) in enumerate(schema):
            if columns and name not in columns:
                continue

            offset, csize, usize = metadata[i]
            f.seek(offset)
            raw = zlib.decompress(f.read(csize))

            if dtype == TYPE_INT32:
                result[name] = list(struct.unpack("<" + "i"*num_rows, raw))

            elif dtype == TYPE_FLOAT64:
                result[name] = list(struct.unpack("<" + "d"*num_rows, raw))

            elif dtype == TYPE_STRING:
                data = raw[:-4*num_rows]
                offs = struct.unpack("<" + "i"*num_rows, raw[-4*num_rows:])
                strings = []
                prev = 0
                for o in offs:
                    strings.append(data[prev:o].decode())
                    prev = o
                result[name] = strings

        return result
