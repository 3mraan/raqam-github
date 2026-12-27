#!/usr/bin/env python3
"""لغة الأرقام: بايثون مكتوبة بالأكواد الرقمية.

    python raqam.py                 وضع تفاعلي
    python raqam.py app.rqm         تشغيل ملف
    python raqam.py show app.rqm    عرض كود بايثون الناتج
    python raqam.py encode app.py   تحويل بايثون لأرقام
"""
import os
import re
import sys

CODES = """01 011 0111 01111 02 021 0211 02111 021111 022 0221 02211 022111
0221111 0222 02221 022211 0222111 02221111 02222 03 031 0311 03111 031111 032""".split()
AR_CODES = CODES + """0321 03211 032111 0321111 0322 03221 032211 0322111
03221111""".split()

LOWER = dict(zip(CODES, "abcdefghijklmnopqrstuvwxyz"))
UPPER = {"#" + c: l.upper() for c, l in LOWER.items()}
ARABIC = dict(zip(("$" + c for c in AR_CODES), "ابتثجحخدذرزسشصضطظعغفقكلمنهويءإؤأةئى"))
DECODE = {**LOWER, **UPPER, **ARABIC}
ENCODE = {letter: code for code, letter in DECODE.items()}

CODE_RE = re.compile(r"[#$]?0[123]*")
NUMBER_RE = re.compile(r"\|([0-9]+(?:\.[0-9]+)?)\|")
SMART_QUOTES = {"“": '"', "”": '"', "‘": "'", "’": "'"}


class RaqamError(Exception):
    pass


def _error(src, pos, message):
    line = src.count("\n", 0, pos) + 1
    raise RaqamError("سطر %d: %s" % (line, message))


def _end_of_line(src, i):
    end = src.find("\n", i)
    return len(src) if end == -1 else end


def decode(src):
    """أرقام -> بايثون"""
    out, i, quote = [], 0, None
    while i < len(src):
        c = src[i]
        if quote is None:
            c = SMART_QUOTES.get(c, c)

        # تعليق: # مش وراها 0
        if quote is None and c == "#" and src[i + 1:i + 2] != "0":
            end = _end_of_line(src, i)
            out.append(src[i:end])
            i = end
            continue

        if c == "\\":
            nxt = src[i + 1:i + 2]
            if nxt in ("#", "$", "|"):          # الرمز نفسه من غير تحويل
                out.append(nxt)
                i += 2
            elif nxt in ("\\", '"', "'"):
                out.append(c + nxt)
                i += 2
            else:
                out.append(c)
                i += 1
            continue

        match = CODE_RE.match(src, i)
        if match:
            code = match.group()
            if code not in DECODE:
                _error(src, i, "كود غير معروف: " + code)
            out.append(DECODE[code])
            i = match.end()
            continue

        match = NUMBER_RE.match(src, i)
        if match:
            out.append(match.group(1))
            i = match.end()
            continue

        if c in "0123456789":
            _error(src, i, "الرقم %s لازم يتكتب كده |%s|" % (c, c))

        # متابعة بداية ونهاية النصوص
        if c in "\"'":
            triple = src[i:i + 3] if src[i:i + 3] == c * 3 else None
            if quote is None:
                quote = triple or c
                out.append(quote)
                i += len(quote)
                continue
            if src.startswith(quote, i) or (len(quote) == 1 and SMART_QUOTES.get(src[i]) == quote):
                out.append(quote)
                i += len(quote)
                quote = None
                continue
        elif quote and len(quote) == 1 and SMART_QUOTES.get(c) == quote:
            out.append(quote)
            i += 1
            quote = None
            continue

        out.append(c)
        i += 1
    return "".join(out)


def encode(src):
    """بايثون -> أرقام"""
    out, i, quote = [], 0, None
    while i < len(src):
        c = src[i]
        if quote is None and c == "#":
            end = _end_of_line(src, i)
            comment = src[i + 1:end]
            out.append("#" + (" " if comment.startswith("0") else "") + comment)
            i = end
            continue
        if c == "\\" and i + 1 < len(src):
            nxt = src[i + 1]
            out.append("\\" + ENCODE.get(nxt, nxt))
            i += 2
            continue
        if c in "0123456789":
            match = re.compile(r"[0-9]+(?:\.[0-9]+)?").match(src, i)
            out.append("|%s|" % match.group())
            i = match.end()
            continue
        if c in "\"'":
            triple = src[i:i + 3] if src[i:i + 3] == c * 3 else None
            if quote is None:
                quote = triple or c
                out.append(quote)
                i += len(quote)
                continue
            if src.startswith(quote, i):
                out.append(quote)
                i += len(quote)
                quote = None
                continue
        if c in "#$|":
            out.append("\\" + c)
        else:
            out.append(ENCODE.get(c, c))
        i += 1
    return "".join(out)


def run(source, filename, env):
    exec(compile(decode(source), filename, "exec"), env)


def interactive():
    print("لغة الأرقام - اكتب الكود وبعدين سطر فاضي للتشغيل (Ctrl+C للخروج)")
    env = {"__name__": "__main__", "exit": sys.exit}
    while True:
        lines = []
        try:
            while True:
                line = input("... " if lines else ">>> ")
                if not line:
                    break
                lines.append(line)
        except (EOFError, KeyboardInterrupt):
            print()
            return
        try:
            run("\n".join(lines), "<raqam>", env)
        except Exception as e:
            print("خطأ:", e)


def read(path):
    with open(path, encoding="utf-8-sig") as f:
        return f.read()


def main(args):
    for stream in (sys.stdin, sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    try:
        if not args:
            interactive()
        elif args[0] in ("show", "encode") and len(args) == 2:
            convert = decode if args[0] == "show" else encode
            print(convert(read(args[1])), end="")
        elif len(args) == 1:
            sys.path.insert(0, os.path.dirname(os.path.abspath(args[0])))
            run(read(args[0]), args[0], {"__name__": "__main__", "exit": sys.exit})
        else:
            print(__doc__)
    except RaqamError as e:
        sys.exit("خطأ: %s" % e)


if __name__ == "__main__":
    main(sys.argv[1:])
