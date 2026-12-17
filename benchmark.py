from Bots.BAFFE import chess_bot, get_new_board
import numpy as np
import time

def do_benchmark(tests):
    passed = 0
    bench_start = time.time()
    print("")
    for test in tests:
        board = np.array(test["board"])
        start = time.time()
        move = chess_bot(test["player_sequence"], board.copy(), 1)
        ms = (time.time() - start) * 1000

        new_board = get_new_board(board.copy(),move)

        test_passed = np.array_equal(new_board, np.array(test["expected_board"]))
        if test_passed:
          passed += 1

        print("\033[32mPASS\033[0m" if test_passed else "\033[31mFAIL\033[0m", test["name"], f"in {round(ms)} ms")

    print("\033[1m" + f"\n{passed} / {len(tests)} passed" + "\033[0m", f"\nBechmark duration : {round((time.time()-bench_start)*1000)} ms\n")

# Best Lichess masters move (explorer.lichess.ovh/masters)

tests = [
    {
        "name": "King's Pawn Game, best e4 (e2e4)",
        "player_sequence": "0w0",
        "board": [
            ["rw","nw","bw","kw","qw","bw","nw","rw"],
            ["pw","pw","pw","pw","pw","pw","pw","pw"],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["pb","pb","pb","pb","pb","pb","pb","pb"],
            ["rb","nb","bb","kb","qb","bb","nb","rb"],
        ],
        "expected_board": [
            ["rw","nw","bw","kw","qw","bw","nw","rw"],
            ["pw","pw","pw","pw","","pw","pw","pw"],
            ["","","","","","","",""],
            ["","","","","pw","","",""],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["pb","pb","pb","pb","pb","pb","pb","pb"],
            ["rb","nb","bb","kb","qb","bb","nb","rb"],
        ],
    },
    {
        "name": "Queen's Pawn Game, best d4 (d2d4)",
        "player_sequence": "0w0",
        "board": [
            ["rw","nw","bw","kw","qw","bw","nw","rw"],
            ["pw","pw","pw","pw","pw","pw","pw","pw"],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["pb","pb","pb","pb","pb","pb","pb","pb"],
            ["rb","nb","bb","kb","qb","bb","nb","rb"],
        ],
        "expected_board": [
            ["rw","nw","bw","kw","qw","bw","nw","rw"],
            ["pw","pw","pw","","pw","pw","pw","pw"],
            ["","","","","","","",""],
            ["","","","pw","","","",""],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["pb","pb","pb","pb","pb","pb","pb","pb"],
            ["rb","nb","bb","kb","qb","bb","nb","rb"],
        ],
    },
    {
        "name": "Zukertort Opening, best Nf3 (g1f3)",
        "player_sequence": "0w0",
        "board": [
            ["rw","nw","bw","kw","qw","bw","nw","rw"],
            ["pw","pw","pw","pw","pw","pw","pw","pw"],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["pb","pb","pb","pb","pb","pb","pb","pb"],
            ["rb","nb","bb","kb","qb","bb","nb","rb"],
        ],
        "expected_board": [
            ["rw","nw","bw","kw","qw","bw","","rw"],
            ["pw","pw","pw","pw","pw","pw","pw","pw"],
            ["","","","","","nw","",""],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["pb","pb","pb","pb","pb","pb","pb","pb"],
            ["rb","nb","bb","kb","qb","bb","nb","rb"],
        ],
    },
    {
        "name": "English Opening, best c4 (c2c4)",
        "player_sequence": "0w0",
        "board": [
            ["rw","nw","bw","kw","qw","bw","nw","rw"],
            ["pw","pw","pw","pw","pw","pw","pw","pw"],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["pb","pb","pb","pb","pb","pb","pb","pb"],
            ["rb","nb","bb","kb","qb","bb","nb","rb"],
        ],
        "expected_board": [
            ["rw","nw","bw","kw","qw","bw","nw","rw"],
            ["pw","pw","","pw","pw","pw","pw","pw"],
            ["","","","","","","",""],
            ["","","pw","","","","",""],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["pb","pb","pb","pb","pb","pb","pb","pb"],
            ["rb","nb","bb","kb","qb","bb","nb","rb"],
        ],
    },
    {
        "name": "Hungarian Opening, best g3 (g2g3)",
        "player_sequence": "0w0",
        "board": [
            ["rw","nw","bw","kw","qw","bw","nw","rw"],
            ["pw","pw","pw","pw","pw","pw","pw","pw"],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["pb","pb","pb","pb","pb","pb","pb","pb"],
            ["rb","nb","bb","kb","qb","bb","nb","rb"],
        ],
        "expected_board": [
            ["rw","nw","bw","kw","qw","bw","nw","rw"],
            ["pw","pw","pw","pw","pw","pw","","pw"],
            ["","","","","","","pw",""],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["pb","pb","pb","pb","pb","pb","pb","pb"],
            ["rb","nb","bb","kb","qb","bb","nb","rb"],
        ],
    },
    {
        "name": "Nimzo-Larsen Attack, best b3 (b2b3)",
        "player_sequence": "0w0",
        "board": [
            ["rw","nw","bw","kw","qw","bw","nw","rw"],
            ["pw","pw","pw","pw","pw","pw","pw","pw"],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["pb","pb","pb","pb","pb","pb","pb","pb"],
            ["rb","nb","bb","kb","qb","bb","nb","rb"],
        ],
        "expected_board": [
            ["rw","nw","bw","kw","qw","bw","nw","rw"],
            ["pw","","pw","pw","pw","pw","pw","pw"],
            ["","pw","","","","","",""],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["pb","pb","pb","pb","pb","pb","pb","pb"],
            ["rb","nb","bb","kb","qb","bb","nb","rb"],
        ],
    },
    {
        "name": "Bird Opening, best f4 (f2f4)",
        "player_sequence": "0w0",
        "board": [
            ["rw","nw","bw","kw","qw","bw","nw","rw"],
            ["pw","pw","pw","pw","pw","pw","pw","pw"],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["pb","pb","pb","pb","pb","pb","pb","pb"],
            ["rb","nb","bb","kb","qb","bb","nb","rb"],
        ],
        "expected_board": [
            ["rw","nw","bw","kw","qw","bw","nw","rw"],
            ["pw","pw","pw","pw","pw","","pw","pw"],
            ["","","","","","","",""],
            ["","","","","","pw","",""],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["pb","pb","pb","pb","pb","pb","pb","pb"],
            ["rb","nb","bb","kb","qb","bb","nb","rb"],
        ],
    },
    {
        "name": "Van Geet Opening, best Nc3 (b1c3)",
        "player_sequence": "0w0",
        "board": [
            ["rw","nw","bw","kw","qw","bw","nw","rw"],
            ["pw","pw","pw","pw","pw","pw","pw","pw"],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["pb","pb","pb","pb","pb","pb","pb","pb"],
            ["rb","nb","bb","kb","qb","bb","nb","rb"],
        ],
        "expected_board": [
            ["rw","","bw","kw","qw","bw","nw","rw"],
            ["pw","pw","pw","pw","pw","pw","pw","pw"],
            ["","","nw","","","","",""],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["pb","pb","pb","pb","pb","pb","pb","pb"],
            ["rb","nb","bb","kb","qb","bb","nb","rb"],
        ],
    },
    {
        "name": "Polish Opening, best b4 (b2b4)",
        "player_sequence": "0w0",
        "board": [
            ["rw","nw","bw","kw","qw","bw","nw","rw"],
            ["pw","pw","pw","pw","pw","pw","pw","pw"],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["pb","pb","pb","pb","pb","pb","pb","pb"],
            ["rb","nb","bb","kb","qb","bb","nb","rb"],
        ],
        "expected_board": [
            ["rw","nw","bw","kw","qw","bw","nw","rw"],
            ["pw","","pw","pw","pw","pw","pw","pw"],
            ["","","","","","","",""],
            ["","pw","","","","","",""],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["pb","pb","pb","pb","pb","pb","pb","pb"],
            ["rb","nb","bb","kb","qb","bb","nb","rb"],
        ],
    },
    {
        "name": "Van't Kruijs Opening, best e3 (e2e3)",
        "player_sequence": "0w0",
        "board": [
            ["rw","nw","bw","kw","qw","bw","nw","rw"],
            ["pw","pw","pw","pw","pw","pw","pw","pw"],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["pb","pb","pb","pb","pb","pb","pb","pb"],
            ["rb","nb","bb","kb","qb","bb","nb","rb"],
        ],
        "expected_board": [
            ["rw","nw","bw","kw","qw","bw","nw","rw"],
            ["pw","pw","pw","pw","","pw","pw","pw"],
            ["","","","","pw","","",""],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["pb","pb","pb","pb","pb","pb","pb","pb"],
            ["rb","nb","bb","kb","qb","bb","nb","rb"],
        ],
    },
    {
        "name": "Anderssen's Opening, best a3 (a2a3)",
        "player_sequence": "0w0",
        "board": [
            ["rw","nw","bw","kw","qw","bw","nw","rw"],
            ["pw","pw","pw","pw","pw","pw","pw","pw"],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["pb","pb","pb","pb","pb","pb","pb","pb"],
            ["rb","nb","bb","kb","qb","bb","nb","rb"],
        ],
        "expected_board": [
            ["rw","nw","bw","kw","qw","bw","nw","rw"],
            ["","pw","pw","pw","pw","pw","pw","pw"],
            ["pw","","","","","","",""],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["pb","pb","pb","pb","pb","pb","pb","pb"],
            ["rb","nb","bb","kb","qb","bb","nb","rb"],
        ],
    },
    {
        "name": "Mieses Opening, best d3 (d2d3)",
        "player_sequence": "0w0",
        "board": [
            ["rw","nw","bw","kw","qw","bw","nw","rw"],
            ["pw","pw","pw","pw","pw","pw","pw","pw"],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["pb","pb","pb","pb","pb","pb","pb","pb"],
            ["rb","nb","bb","kb","qb","bb","nb","rb"],
        ],
        "expected_board": [
            ["rw","nw","bw","kw","qw","bw","nw","rw"],
            ["pw","pw","pw","","pw","pw","pw","pw"],
            ["","","","pw","","","",""],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["","","","","","","",""],
            ["pb","pb","pb","pb","pb","pb","pb","pb"],
            ["rb","nb","bb","kb","qb","bb","nb","rb"],
        ],
    },
]

do_benchmark(tests)