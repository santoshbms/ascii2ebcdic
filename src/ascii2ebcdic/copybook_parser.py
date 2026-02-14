import re
from dataclasses import dataclass, field
from typing import List, Optional

@dataclass
class CopybookField:
    level: int
    name: str
    pic: Optional[str]
    length: Optional[int]
    occurs: Optional[int] = None
    redefines: Optional[str] = None
    comp3: bool = False
    comp: bool = False
    sign_leading: bool = False
    sign_trailing: bool = False
    children: List["CopybookField"] = field(default_factory=list)

def compute_pic_length(pic: str) -> int:
    m = re.match(r"([X9])(?:\((\d+)\))?", pic)
    if not m:
        return 0
    return int(m.group(2)) if m.group(2) else 1

def parse_copybook(path: str) -> List[CopybookField]:
    fields: List[CopybookField] = []
    stack: List[CopybookField] = []

    line_re = re.compile(
        r"^\s*(\d+)\s+(\w+)"
        r"(?:\s+REDEFINES\s+(\w+))?"
        r"(?:\s+PIC\s+([XS9V\(\)]+))?"
        r"(?:\s+OCCURS\s+(\d+))?"
        r"(?:\s+(COMP-3|COMP))?"
        r"(?:\s+SIGN\s+(LEADING|TRAILING))?",
        re.IGNORECASE,
    )

    with open(path) as f:
        for line in f:
            m = line_re.search(line)
            if not m:
                continue

            level = int(m.group(1))
            name = m.group(2)
            redefines = m.group(3)
            pic = m.group(4)
            occurs = int(m.group(5)) if m.group(5) else None
            comp_flag = m.group(6).upper() if m.group(6) else None
            comp3 = comp_flag == "COMP-3"
            comp = comp_flag == "COMP"
            sign_flag = m.group(7).upper() if m.group(7) else None
            sign_leading = sign_flag == "LEADING"
            sign_trailing = sign_flag == "TRAILING"

            length = compute_pic_length(pic) if pic else None

            field_obj = CopybookField(
                level, name, pic, length, occurs, redefines,
                comp3, comp, sign_leading, sign_trailing
            )

            while stack and stack[-1].level >= level:
                stack.pop()

            if stack:
                stack[-1].children.append(field_obj)
            else:
                fields.append(field_obj)

            stack.append(field_obj)

    return fields
