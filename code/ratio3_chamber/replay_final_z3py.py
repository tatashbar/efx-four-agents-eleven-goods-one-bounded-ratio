"""Decide the frozen formula final.smt2 with the z3 Python package (Windows, Linux, macOS).

    pip install z3-solver
    python replay_final_z3py.py

Only the answer "unsat" is accepted. The run may take several minutes.
"""
import hashlib
import pathlib
import time

import z3

path = pathlib.Path(__file__).with_name("final.smt2")
data = path.read_bytes()
assert len(data) == 817237
assert hashlib.sha256(data).hexdigest() == "eee0abd78ff286d551773c424fec9cceb842e8183b29a74edc3bfeb594718016"
solver = z3.Solver()
solver.set("timeout", 3600000)
solver.from_string(data.decode("ascii"))
assert len(solver.assertions()) == 1021
start = time.monotonic()
answer = solver.check()
print("z3", z3.get_version_string(), "answer", answer, "seconds", round(time.monotonic() - start, 1))
assert answer == z3.unsat
