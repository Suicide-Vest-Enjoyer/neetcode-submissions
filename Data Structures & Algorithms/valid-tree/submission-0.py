from typing import List

class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # Krok 1: szybka kontrola liczby krawędzi
        if len(edges) != n - 1:
            return False

        # Krok 2: każdy węzeł zaczyna jako własny "przywódca" grupy
        leader_of = list(range(n))

        # Krok 3: funkcja szukająca przywódcy grupy danego węzła
        def find_leader(node: int) -> int:
            while leader_of[node] != node:
                # kompresja ścieżki: przeskakujemy do "dziadka"
                leader_of[node] = leader_of[leader_of[node]]
                node = leader_of[node]
            return node

        # Krok 4: łączymy węzły krawędź po krawędzi
        for node_a, node_b in edges:
            leader_a = find_leader(node_a)
            leader_b = find_leader(node_b)

            if leader_a == leader_b:
                return False  # już w jednej grupie, więc ta krawędź tworzy cykl

            leader_of[leader_a] = leader_b  # scalamy dwie grupy

        # Krok 5: brak cykli i n-1 krawędzi, więc to drzewo
        return True