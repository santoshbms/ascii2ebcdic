from typing import Dict, List, Optional
from .copybook_parser import CopybookField
from .encoder import encode_text, encode_zoned, encode_comp3, encode_comp
from .redefines_rules import RedefinesResolver

def flatten_fields(fields, resolver=None, record=None):
    flat = []

    def walk(field, prefix="", parent_group=None):
        name = prefix + field.name

        if field.redefines and parent_group and resolver and record:
            chosen = resolver.choose_redefine(parent_group, record)
            if chosen and field.name != chosen:
                return

        if field.occurs:
            for i in range(field.occurs):
                for child in field.children:
                    walk(child, f"{name}-{i+1}.", parent_group=name)
            return

        if field.children:
            for child in field.children:
                walk(child, name + ".", parent_group=name)
            return

        flat.append(field)

    for f in fields:
        walk(f)

    return flat

def encode_record(fields, record, resolver=None):
    flat = flatten_fields(fields, resolver, record)
    out = bytearray()

    for f in flat:
        value = record.get(f.name, "")

        if f.comp3:
            out.extend(encode_comp3(str(value), f.length))
        elif f.comp:
            out.extend(encode_comp(str(value), f.length))
        elif f.sign_leading or f.sign_trailing:
            out.extend(
                encode_zoned(
                    str(value),
                    f.length,
                    leading=f.sign_leading,
                    trailing=f.sign_trailing,
                )
            )
        elif f.pic and f.pic.startswith("X"):
            out.extend(encode_text(str(value), f.length))
        else:
            out.extend(encode_text(str(value), f.length))

    return bytes(out)
