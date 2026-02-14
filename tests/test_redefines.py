from ascii2ebcdic.redefines_rules import RedefinesRule, RedefinesRuleSet, RedefinesResolver

def test_redefines_resolver_basic():
    ruleset = RedefinesRuleSet([
        RedefinesRule(
            group_name="DETAIL-REC",
            discriminator_field="REC-TYPE",
            mapping={"H": "HDR-REC", "D": "DET-REC"},
        )
    ])
    resolver = RedefinesResolver(ruleset)

    assert resolver.choose_redefine("DETAIL-REC", {"REC-TYPE": "H"}) == "HDR-REC"
    assert resolver.choose_redefine("DETAIL-REC", {"REC-TYPE": "D"}) == "DET-REC"
    assert resolver.choose_redefine("DETAIL-REC", {"REC-TYPE": "X"}) is None
