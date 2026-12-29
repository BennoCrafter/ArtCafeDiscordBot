import ast
import operator

MAX_POWER_BASE = 10**6
MAX_EXPONENT = 100


def _power(base, exponent):
    # Without limits, 9**9**9 would freeze the bot.
    if abs(base) > MAX_POWER_BASE or abs(exponent) > MAX_EXPONENT:
        raise ValueError("Power too large")
    return base**exponent


OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: _power,
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}


def _evaluate(node: ast.AST):
    if isinstance(node, ast.Constant) and type(node.value) in (int, float):
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in OPERATORS:
        return OPERATORS[type(node.op)](_evaluate(node.left), _evaluate(node.right))
    if isinstance(node, ast.UnaryOp) and type(node.op) in OPERATORS:
        return OPERATORS[type(node.op)](_evaluate(node.operand))
    raise ValueError("Not plain maths")


def calculate(text: str) -> int | None:
    """Result of a maths expression, cut to a whole number, or None if it is not one. Never runs code."""
    try:
        return int(_evaluate(ast.parse(text.strip(), mode="eval").body))
    except (SyntaxError, ValueError, TypeError, ArithmeticError, RecursionError, MemoryError):
        return None
