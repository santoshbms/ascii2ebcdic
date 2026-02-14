from ascii2ebcdic.copybook_parser import parse_copybook

def test_parse_simple_copybook(tmp_path):
    cb = tmp_path / "cust.cpy"
    cb.write_text(
        "01 CUSTOMER-REC.\n"
        "   05 CUST-ID        PIC 9(5).\n"
        "   05 CUST-NAME      PIC X(10).\n"
    )

    fields = parse_copybook(str(cb))
    assert len(fields) == 1
    rec = fields[0]
    assert rec.name == "CUSTOMER-REC"
    assert len(rec.children) == 2
    assert rec.children[0].length == 5
    assert rec.children[1].length == 10
