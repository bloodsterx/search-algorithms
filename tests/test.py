import pytest
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from hidden_path import SearchGraph, extract_config, dfs, bfs

PASS = "\033[92mPASS\033[0m"
FAIL = "\033[91mFAIL\033[0m"


def check(label, expected, actual):
    status = PASS if expected == actual else FAIL
    print(f"  {status} {label}")
    print(f"    expected: {expected}")
    print(f"    actual:   {actual}")
    assert expected == actual


class TestFindTps:
    def test_example2_teleporter_pair(self):
        """example2.txt has a 1-2 pair: entrance '1' at (2,1), exit '2' at (4,0)"""
        print("\n--- example2.txt teleporter pair ---")
        config = extract_config(os.path.join(os.path.dirname(__file__), "..", "example2.txt"))
        cols, rows = int(config["dims"][0]), int(config["dims"][1])
        g = SearchGraph(config["map"], rows, cols, config["s0"])
        g.find_tps()

        print(f"  grid:  {g.g}")
        print(f"  tp:    {g.tp}")
        check("'1' in tp", True, "1" in g.tp)
        check("tp['1'] entrance-exit", [(2, 1), (4, 0)], g.tp["1"])

    def test_no_teleporters(self):
        """example1.txt has no teleporters"""
        print("\n--- example1.txt no teleporters ---")
        config = extract_config(os.path.join(os.path.dirname(__file__), "..", "example1.txt"))
        cols, rows = int(config["dims"][0]), int(config["dims"][1])
        g = SearchGraph(config["map"], rows, cols, config["s0"])
        g.find_tps()

        print(f"  grid:  {g.g}")
        print(f"  tp:    {g.tp}")
        check("tp is empty", {}, g.tp)

    def test_multiple_teleporter_pairs(self):
        """Two pairs: 1-2 and 3-4"""
        print("\n--- synthetic: two teleporter pairs ---")
        grid = [
            ["1", ".", "2"],
            ["3", ".", "4"],
        ]
        g = SearchGraph(grid, rows=2, cols=3, start=("0", "0"))
        g.find_tps()

        print(f"  grid:  {g.g}")
        print(f"  tp:    {g.tp}")
        check("tp['1'] pair", [(0, 0), (2, 0)], g.tp["1"])
        check("tp['3'] pair", [(0, 1), (2, 1)], g.tp["3"])

class TestDFS:
    def test_basic(self):
        config = extract_config(os.path.join(os.path.dirname(__file__), "basic.txt"))
        cols, rows = int(config["dims"][0]), int(config["dims"][1])
        G = SearchGraph(config["map"], rows, cols, config["s0"])
        G.find_tps()
        found = dfs(G)
        assert found
        assert G.expanded == [(0, 0), (1, 0), (2, 0), (3, 0), (2, 2), (3, 2), (3, 3), (2, 3), (1, 3)]
        assert G.path == [(0, 0), (1, 0), (2, 0), (3, 0), (2, 2), (2, 3), (1, 3)]
        assert G.calc_cost() == 5