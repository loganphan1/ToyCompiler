#!/usr/bin/env python3
import sys
import re

register_map = ["$t0","$t1","$t2","$t3","$t4","$t5","$t6"]
next_register = 0
variables = {}

def get_register(variable):
    global next_register
    if variable not in variables:
        variables[variable] = register_map[next_register]
        next_register += 1
    return variables[variable]

def translate_line(line: str):
    original = line.strip()
    
    if not original or original.startswith("//") or original.startswith("#"):
        return ""
    
    if re.match(r'const\s+char\*\s\w+\s*=\s*".*";', original):
        return ""
    
    if original in ("{", "}"):
        return ""
    if original.endswith(":"):
        label = original[:-1]
        return f"{label}:\n"
    
    m= re.match(r'int\s+(\w+)\s*=\s*(\d+);',original)
    if m:
        var, val = m.groups()
        reg = get_register(var)
        return f"li {reg}, {val}\n"
    
    m = re.match(r'(\w+)\s*=\s*\1\s*\+\s*1\s*;', original)
    if m:
        var = m.group(1)
        reg = variables[var]
        return f"addi {reg}, {reg}, 1\n"

    m = re.match(r'if\s*\(\s*(\w+)\s*%\s*(\d+)\s*==\s*0\s*\)\s*goto\s+(\w+)\s*;',original)
    if m:
        var,N, label = m.groups()
        reg = variables[var]
        return f"li $t1, {N}\ndiv {reg}, $t1\nmfhi $t2\nbeq $t2, $zero, {label}\n"
    
    m = re.match(r'if\s*\(\s*(\w+)\s*>\s*(\d+)\s*\)\s*goto\s+(\w+)\s*;',original)
    if m:
        var, N, label = m.groups()
        reg = variables[var]
        return f"li $t1, {N}\nslt $t2, $t1, {reg}\nbne $t2, $zero, {label}\n"

    if original.startswith("goto "):
        jump = original[5:].strip(";")
        return f"j {jump}\n"
    
    m= re.match(r'printf\("%d",\s*(\w+)\s*\);',original)
    if m:
        var = m.group(1)
        reg = variables[var]
        return f"move $a0, {reg}\nli $v0, 1\nsyscall\n"

    if re.match(r'printf\(\s*"\\n"\s*\);',original):
        return "li $v0, 11\nli $a0, 10\nsyscall\n"
    

    m = re.match(r'printf\(\s*(fizz|buzz|fizzbuzz)\);',original)
    if m:
        text = m.group(1)
        map = {"fizz":"Fizz","buzz":"Buzz","fizzbuzz":"FizzBuzz"}
        code = "li $v0, 11\n"
        for ch in map[text]:
            code += f"li $a0, {ord(ch)}\nsyscall\n"
        return code
    
    if re.match(r'return\s+0\s*;', original):
        return "li $v0, 10\nsyscall\n"
    
    if original.startswith("int main"):
        return "main:\n"

    return "XXXXXXXX\n"
    

def main(argv):
    if len(argv) < 3:
        print("Usage: toycompiler.py <input.c> <output.asm>")
        sys.exit(1)
    in_path, out_path = argv[1], argv[2]
    try:
        with open(in_path, "r") as fin, open(out_path, "w") as fout:
            for line_number, line in enumerate(fin, start=1):
                try:
                    fout.write(translate_line(line))
                except Exception as exc:
                    fout.write("XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX\n")
                    sys.stderr.write(f"[Line {line_number}] {exc}\n")

    except FileNotFoundError as exc:
        print(f"File error: {exc}")
        sys.exit(1)

if __name__ == "__main__":
    main(sys.argv)
