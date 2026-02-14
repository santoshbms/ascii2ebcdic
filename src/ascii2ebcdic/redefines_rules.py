from dataclasses import dataclass
from typing import Dict, List, Optional

@dataclass
class RedefinesRule:
    group_name: str
    discriminator_field: str
    mapping: Dict[str, str]

@dataclass
class RedefinesRuleSet:
    rules: List[RedefinesRule]

    def find_rule_for_group(self, group_name: str) -> Optional[RedefinesRule]:
        for r in self.rules:
            if r.group_name == group_name:
                return r
        return None

class RedefinesResolver:
    def __init__(self, ruleset: RedefinesRuleSet):
        self.ruleset = ruleset

    def choose_redefine(self, group_name: str, record: dict) -> Optional[str]:
        rule = self.ruleset.find_rule_for_group(group_name)
        if not rule:
            return None
        disc_value = record.get(rule.discriminator_field)
        if disc_value is None:
            return None
        return rule.mapping.get(disc_value)
