from writer import write_custom, TYPE_INT32, TYPE_FLOAT64, TYPE_STRING

schema = {
    "id": TYPE_INT32,
    "name": TYPE_STRING,
    "salary": TYPE_FLOAT64
}

write_custom("sample.csv", "output.cstm", schema)
print("CSV converted to custom format")
