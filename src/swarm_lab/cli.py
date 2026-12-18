"""CLI: demo | simulate <file.json> | grafico [path] | serve | --version."""
import json
import sys

from .core import VERSION, compute, grafico_svg, score_of, verdict


def print_result(raw=None):
    metrics = compute(raw)
    for m in metrics:
        print(f"{m.key}: {m.value:.{m.dec}f} {m.unit}".rstrip())
    print(f"verdict: {verdict(score_of(metrics))}")


def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    cmd = args[0] if args else "demo"
    if cmd in ("--version", "version"):
        print(f"ara2010 {VERSION}")
    elif cmd == "demo":
        print_result()
    elif cmd == "simulate":
        if len(args) < 2:
            print("usage: ara2010 simulate exemplo/cenario.json", file=sys.stderr); return 2
        try:
            with open(args[1], encoding="utf-8") as fh:
                print_result(json.load(fh))
        except Exception as exc:
            print(f"invalid JSON: {exc}", file=sys.stderr); return 1
    elif cmd == "grafico":
        if len(args) >= 2:
            with open(args[1], "w", encoding="utf-8", newline="\n") as fh:
                fh.write(grafico_svg())
        else:
            sys.stdout.write(grafico_svg())
    elif cmd == "serve":
        from .server import serve
        serve()
    else:
        print("commands: demo | simulate <file.json> | grafico [path] | serve | --version", file=sys.stderr)
        return 2
    return 0
