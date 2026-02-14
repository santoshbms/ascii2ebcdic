from typing import Dict, Iterable, Optional
from .copybook_parser import parse_copybook
from .layout import encode_record
from .redefines_rules import RedefinesResolver

def convert_records_to_bytes(copybook_path, records, resolver=None):
    fields = parse_copybook(copybook_path)
    out = bytearray()
    for rec in records:
        out.extend(encode_record(fields, rec, resolver))
    return bytes(out)

def convert_records_to_file(copybook_path, records, output_path, resolver=None):
    data = convert_records_to_bytes(copybook_path, records, resolver)
    with open(output_path, "wb") as f:
        f.write(data)
