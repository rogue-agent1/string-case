#!/usr/bin/env python3
"""string_case - String case converter."""
import sys, argparse, json, re

def split_words(s):
    s = re.sub(r"([a-z])([A-Z])", r"_", s)
    return re.findall(r"[a-zA-Z0-9]+", s.lower())

def to_camel(words): return words[0] + "".join(w.capitalize() for w in words[1:]) if words else ""
def to_pascal(words): return "".join(w.capitalize() for w in words)
def to_snake(words): return "_".join(words)
def to_kebab(words): return "-".join(words)
def to_constant(words): return "_".join(w.upper() for w in words)
def to_title(words): return " ".join(w.capitalize() for w in words)
def to_dot(words): return ".".join(words)

def main():
    p = argparse.ArgumentParser(description="Case converter")
    p.add_argument("text", nargs="+")
    p.add_argument("--to", choices=["camel","pascal","snake","kebab","constant","title","dot","all"], default="all")
    args = p.parse_args()
    for t in args.text:
        words = split_words(t)
        if args.to == "all":
            print(json.dumps({"input": t, "camel": to_camel(words), "pascal": to_pascal(words), "snake": to_snake(words), "kebab": to_kebab(words), "constant": to_constant(words), "title": to_title(words), "dot": to_dot(words)}))
        else:
            fns = {"camel": to_camel, "pascal": to_pascal, "snake": to_snake, "kebab": to_kebab, "constant": to_constant, "title": to_title, "dot": to_dot}
            print(fns[args.to](words))

if __name__ == "__main__": main()
