class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        seen = []

        for a, b in edges:
            matching = []

            for component in seen:
                if a in component or b in component:
                    matching.append(component)

            if not matching:
                seen.append({a, b})
            else:
                merged = {a, b}

                for component in matching:
                    merged.update(component)
                    seen.remove(component)

                seen.append(merged)

        return len(seen) + (n - len(set().union(*seen) if seen else set()))