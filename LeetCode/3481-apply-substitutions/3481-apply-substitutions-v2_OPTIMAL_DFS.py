from collections import defaultdict


class Solution:
    def applySubstitutions(self, replacements: List[List[str]], text: str) -> str:
        replacement_map: dict[str, str] = defaultdict(str)

        for k, v in replacements:
            replacement_map[k] = v

        def replace(text: str) -> str:
            idx, n = 0, len(text)
            result: str = ""

            while idx < n:
                if text[idx] != "%":
                    result += text[idx]
                    idx += 1
                else:
                    key = text[idx + 1]
                    value = replacement_map[key]

                    if "%" in value:
                        value = replace(value)
                        replacement_map[key] = value

                    result += value
                    idx += 3
            return result

        return replace(text)
