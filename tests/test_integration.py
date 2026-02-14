from ascii2ebcdic.converter import convert_records_to_bytes
from ascii2ebcdic.redefines_rules import RedefinesRule, RedefinesRuleSet, RedefinesResolver

def test_integration_occurs_redefines_sign(tmp_path):
    cb = tmp_path / "layout.cpy"
    cb.write_text(
        "01 DETAIL-REC.\n"
        "   05 REC-TYPE          PIC X(1).\n"
        "   05 HDR-REC REDEFINES REC-TYPE.\n"
        "      10 HDR-FLAG       PIC X(1).\n"
        "   05 DET-REC REDEFINES REC-TYPE.\n"
        "      10 AMOUNT         PIC 9(5) SIGN TRAILING.\n"
        "   05 ITEMS OCCURS 2.\n"
        "      10 ITEM-CODE      PIC X(3).\n"
    )

    ruleset = RedefinesRuleSet([
        RedefinesRule(
            group_name="DETAIL-REC",
            discriminator_field="REC-TYPE",
            mapping={"H": "HDR-REC", "D": "DET-REC"},
        )
    ])
    resolver = RedefinesResolver(ruleset)

    records = [
        {
            "REC-TYPE": "H",
            "HDR-FLAG": "Y",
            "ITEMS-1.ITEM-CODE": "AAA",
            "ITEMS-2.ITEM-CODE": "BBB",
        },
        {
            "REC-TYPE": "D",
            "AMOUNT": "-123",
            "ITEMS-1.ITEM-CODE": "CCC",
            "ITEMS-2.ITEM-CODE": "DDD",
        },
    ]

    data = convert_records_to_bytes(str(cb), records, resolver)
    assert len(data) > 0
