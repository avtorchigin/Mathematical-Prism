"""Bounded, typed expression trees, canonical IDs and explicit interpretation."""
import hashlib
import json

MAX_DEPTH = 4
MAX_CANDIDATES = 100000

def canonical(node):
    op, *args = node
    if op in ("add", "mul", "eq", "and", "or"):
        args = sorted((canonical(a) for a in args), key=serialize)
    else:
        args = [canonical(a) if isinstance(a, tuple) else a for a in args]
    return (op, *args)

def serialize(node): return json.dumps(node, separators=(",", ":"), ensure_ascii=True)
def identifier(node): return "PCG-" + hashlib.sha256(serialize(canonical(node)).encode()).hexdigest()
def depth(node): return 1 + max((depth(a) for a in node[1:] if isinstance(a, tuple)), default=0)
def complexity(node): return 1 + sum(complexity(a) for a in node[1:] if isinstance(a, tuple))

def evaluate(node, n, digits):
    op, *args = node
    if op == "n": return n
    if op == "const": return args[0]
    if op == "digit": return digits[-1-args[0]] if args[0] < len(digits) else 0
    if op == "count": return digits.count(args[0])
    if op == "sum": return sum(digits)
    if op == "prefix": return tuple(digits[:args[0]])
    if op == "suffix": return tuple(digits[-args[0]:])
    vals = [evaluate(a, n, digits) for a in args]
    if op in ("add", "sub", "mul", "mod"):
        if any(type(v) is not int for v in vals): raise TypeError("arithmetic requires integers")
        if op == "add": out = vals[0] + vals[1]
        elif op == "sub": out = vals[0] - vals[1]
        elif op == "mul": out = vals[0] * vals[1]
        else:
            if vals[1] <= 0: raise ValueError("positive modulus required")
            out = vals[0] % vals[1]
        if abs(out).bit_length() > 4096: raise ValueError("arithmetic resource limit")
        return out
    if op in ("eq", "lt", "le", "gt", "ge"):
        if type(vals[0]) is not type(vals[1]): raise TypeError("comparison types differ")
        return {"eq": lambda: vals[0]==vals[1], "lt": lambda: vals[0]<vals[1], "le": lambda: vals[0]<=vals[1], "gt": lambda: vals[0]>vals[1], "ge": lambda: vals[0]>=vals[1]}[op]()
    if op in ("and", "or"):
        if any(type(v) is not bool for v in vals): raise TypeError("boolean operands required")
        return all(vals) if op == "and" else any(vals)
    if op == "not":
        if type(vals[0]) is not bool: raise TypeError("boolean operand required")
        return not vals[0]
    raise ValueError("unknown or incompatible operator")

def generate(base):
    if base not in (2, 3, 10): raise ValueError("unsupported detector representation")
    raw = []
    for j in range(4):
        for value in range(base): raw.append(("eq", ("digit", j), ("const", value)))
    for value in range(5):
        for d in range(min(base, 4)): raw.append(("eq", ("count", d), ("const", value)))
    for op in ("add", "sub", "mul"):
        for j in range(2):
            for value in range(3): raw.append(("eq", (op, ("digit", j), ("const", 1)), ("const", value)))
    for op in ("lt", "le", "gt", "ge"):
        for j in range(2):
            for value in range(min(base, 3)): raw.append((op, ("digit", j), ("const", value)))
    for op in ("and", "or"):
        for a in range(min(base, 2)):
            for b in range(min(base, 2)):
                raw.append((op, ("eq", ("digit", 0), ("const", a)), ("eq", ("digit", 1), ("const", b))))
        for a in range(min(base, 3)):
            for b in range(min(base, 3)):
                raw.append((op, ("eq", ("count", a), ("const", 1)), ("eq", ("count", b), ("const", 0))))
    for modulus in range(2, 11):
        for value in range(modulus):
            raw.append(("eq", ("mod", ("sum",), ("const", modulus)), ("const", value)))
            raw.append(("eq", ("mod", ("n",), ("const", modulus)), ("const", value)))
    # Prefix/suffix comparisons use tuple constants with the same representation type.
    for k in (1, 2):
        for value in range(base):
            raw.append(("eq", ("prefix", k), ("const", tuple([value]*k))))
            raw.append(("eq", ("suffix", k), ("const", tuple([value]*k))))
    unique = {}
    for tree in raw:
        tree = canonical(tree)
        if depth(tree) > MAX_DEPTH: raise ValueError("generated expression exceeds depth")
        unique[identifier(tree)] = tree
        if len(unique) > MAX_CANDIDATES: raise ValueError("candidate limit")
    return dict(sorted(unique.items()))
