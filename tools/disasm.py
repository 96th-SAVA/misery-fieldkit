"""Print a blueprint function's compiled bytecode as readable lines.

Input is a JSON dump of a cooked asset, as produced by UAssetGUI / UAssetAPI
(https://github.com/atenfyr/UAssetGUI). The bytecode lives in the asset as
deeply nested JSON objects; this walks them and renders one line per statement.

Usage:
    python disasm.py <asset.json> <FunctionName>

Line numbers on the left are statement indexes, not byte offsets. Jump targets
printed by EX_Jump / EX_JumpIfNot are byte offsets as stored in the asset, so
they do not line up with the indexes -- that is expected.
"""
import json
import sys

if len(sys.argv) < 3:
    sys.exit(__doc__)

asset = json.load(open(sys.argv[1], encoding="utf-8"))
wanted = sys.argv[2]


def short(type_name):
    """'EX_Jump, UAssetAPI, Version=...' -> 'EX_Jump'"""
    return type_name.split(".")[-1].split(",")[0]


def pname(prop):
    """Property pointer -> 'Path/To/Name', or '?' if it is not one."""
    try:
        return "/".join(prop["New"]["Path"])
    except Exception:
        return "?"


def rend(x, depth=0):
    """Render one bytecode expression as a single readable string."""
    if not isinstance(x, dict):
        return repr(x)
    t = short(x.get("$type", ""))

    if t == "EX_LocalVariable":
        return f"loc:{pname(x['Variable'])}"
    if t == "EX_InstanceVariable":
        return f"inst:{pname(x['Variable'])}"
    if t == "EX_LocalOutVariable":
        return f"out:{pname(x['Variable'])}"

    if t in ("EX_IntConst", "EX_FloatConst", "EX_DoubleConst",
             "EX_StringConst", "EX_NameConst", "EX_ByteConst"):
        return f"{x.get('Value')}"
    if t == "EX_True":
        return "true"
    if t == "EX_False":
        return "false"
    if t == "EX_Self":
        return "self"
    if t == "EX_NoObject":
        return "null"
    if t == "EX_ObjectConst":
        return f"obj({x.get('Value')})"

    if t in ("EX_CallMath", "EX_FinalFunction", "EX_LocalFinalFunction",
             "EX_VirtualFunction", "EX_LocalVirtualFunction"):
        name = x.get("StackNode") if "StackNode" in x else x.get("VirtualFunctionName")
        args = ", ".join(rend(p) for p in x.get("Parameters", []))
        return f"CALL[{name}]({args})"

    if t == "EX_Context":
        return f"ctx({rend(x.get('ObjectExpression'))}).{rend(x.get('ContextExpression'))}"
    if t == "EX_StructMemberContext":
        return f"{rend(x.get('StructExpression'))}.{pname(x.get('StructMemberExpression', {}))}"
    if t == "EX_PrimitiveCast":
        return f"cast({rend(x.get('Target'))})"

    if t == "EX_SwitchValue":
        cases = "; ".join(
            f"{rend(c.get('CaseIndexValueTerm'))}->{rend(c.get('CaseTerm'))}"
            for c in x.get("Cases", [])
        )
        return f"select({rend(x.get('IndexTerm'))}: {cases}; else {rend(x.get('DefaultTerm'))})"

    if t in ("EX_Let", "EX_LetBool", "EX_LetObj", "EX_LetValueOnPersistentFrame"):
        return f"{rend(x.get('Variable'))} = {rend(x.get('Expression'))}"

    if t == "EX_Jump":
        return f"JUMP -> {x.get('CodeOffset')}"
    if t == "EX_JumpIfNot":
        return f"IFNOT {rend(x.get('BooleanExpression'))} -> {x.get('CodeOffset')}"
    if t == "EX_PushExecutionFlow":
        return f"PUSH -> {x.get('PushingAddress')}"
    if t == "EX_PopExecutionFlow":
        return "POP"
    if t == "EX_PopExecutionFlowIfNot":
        return f"POPIFNOT {rend(x.get('BooleanExpression'))}"
    if t == "EX_ComputedJump":
        return f"COMPJUMP {rend(x.get('CodeOffsetExpression'))}"
    if t == "EX_Return":
        return f"RETURN {rend(x.get('ReturnExpression'))}"
    if t == "EX_EndOfScript":
        return "ENDOFSCRIPT"

    # Anything not handled above: print the node type with its fields rendered.
    fields = {k: v for k, v in x.items() if k != "$type"}
    inner = ", ".join(f"{k}={rend(v)}" for k, v in fields.items())
    return f"{t}({inner})"


found = False
for export in asset["Exports"]:
    if export.get("ObjectName") == wanted:
        found = True
        for i, statement in enumerate(export["ScriptBytecode"]):
            print(f"{i:3}  {rend(statement)}")

if not found:
    names = sorted(
        e.get("ObjectName", "?") for e in asset["Exports"] if "ScriptBytecode" in e
    )
    print(f"no function named {wanted!r} with bytecode in this asset.")
    if names:
        print("functions that do have bytecode:")
        for n in names:
            print(f"  {n}")
