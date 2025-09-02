import re

def dead_code_elimination(code):
    print("\n[1] Dead Code Elimination...")
    lines = code.strip().split('\n')
    declared = set()
    used = set()

    for line in lines:
        m = re.match(r'\s*([a-zA-Z_]\w*)\s*=', line)
        if m:
            declared.add(m.group(1))
    
    for line in lines:
        for token in re.findall(r'\b([a-zA-Z_]\w*)\b', line):
            if token in declared:
                used.add(token)
    
    unused = declared - used
    new_lines = []
    for line in lines:
        m = re.match(r'\s*([a-zA-Z_]\w*)\s*=', line)
        if m and m.group(1) in unused:
            print(f"Removed unused variable: {m.group(1)}")
            continue
        new_lines.append(line)
    
    return '\n'.join(new_lines)

def constant_folding(code):
    print("\n[2] Constant Folding...")
    lines = code.strip().split('\n')
    new_lines = []
    for line in lines:
        match = re.match(r'(\s*[a-zA-Z_]\w*\s*=\s*)([\d+\-*/ ().]+)', line)
        if match:
            lhs, expr = match.groups()
            try:
                value = eval(expr)
                print(f"Folded '{expr}' to '{value}'")
                new_lines.append(f"{lhs}{value}")
                continue
            except:
                pass
        new_lines.append(line)
    return '\n'.join(new_lines)

def common_subexpression_elimination(code):
    print("\n[3] Common Subexpression Elimination...")
    lines = code.strip().split('\n')
    expr_map = {}
    new_lines = []
    for line in lines:
        m = re.match(r'\s*([a-zA-Z_]\w*)\s*=\s*(.+)', line)
        if m:
            var, expr = m.groups()
            expr_norm = re.sub(r'\s+', '', expr)
            if expr_norm in expr_map:
                print(f"Reused '{expr_map[expr_norm]}' for '{var}'")
                new_lines.append(f"{var} = {expr_map[expr_norm]}")
            else:
                expr_map[expr_norm] = var
                new_lines.append(line)
        else:
            new_lines.append(line)
    return '\n'.join(new_lines)

def loop_unrolling(code):
    print("\n[4] Loop Unrolling...")
    lines = code.strip().split('\n')
    new_lines = []
    i = 0
    while i < len(lines):
        line = lines[i]
        match = re.match(r'\s*for\s+([a-zA-Z_]\w*)\s+in\s+range\((\d+)\):', line)
        if match:
            var, end = match.groups()
            end = int(end)
            i += 1
            body = []
            while i < len(lines) and lines[i].startswith('    '):
                body.append(lines[i].strip())
                i += 1
            for val in range(end):
                for b in body:
                    new_lines.append(b.replace(var, str(val)))
        else:
            new_lines.append(line)
            i += 1
    return '\n'.join(new_lines)

def optimize_python_code(code):
    code = dead_code_elimination(code)
    code = constant_folding(code)
    code = common_subexpression_elimination(code)
    code = loop_unrolling(code)
    return code
