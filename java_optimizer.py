import re

def dead_code_elimination(code):
    lines = code.split('\n')
    declared_vars = set()
    used_vars = set()

    for line in lines:
        decl_match = re.match(r'\s*(int|float|double|char|String|boolean)\s+([a-zA-Z_][a-zA-Z0-9_]*)', line)
        if decl_match:
            declared_vars.add(decl_match.group(2))

    for line in lines:
        tokens = re.findall(r'\b([a-zA-Z_][a-zA-Z0-9_]*)\b', line)
        keywords = {'if', 'while', 'for', 'return', 'int', 'float', 'double', 'char', 'String', 'boolean',
                    'public', 'private', 'protected', 'static', 'void', 'class', 'new', 'System', 'out', 'println'}
        for token in tokens:
            if token not in keywords:
                used_vars.add(token)

    unused_vars = declared_vars - used_vars

    new_lines = []
    for line in lines:
        skip = False
        for var in unused_vars:
            if re.match(rf'\s*(int|float|double|char|String|boolean)\s+{var}\b.*;', line):
                skip = True
                break
        if not skip:
            new_lines.append(line)

    return '\n'.join(new_lines)

def loop_unrolling(code):
    lines = code.split('\n')
    new_lines = []
    i = 0
    while i < len(lines):
        line = lines[i]
        for_match = re.match(r'\s*for\s*\(\s*int\s+(\w+)\s*=\s*(\d+)\s*;\s*\1\s*<\s*(\d+)\s*;\s*\1\+\+\s*\)\s*\{?', line)
        if for_match:
            var, start, end = for_match.groups()
            start, end = int(start), int(end)
            if end - start <= 5:
                body = []
                i += 1
                while i < len(lines) and lines[i].strip() != '}':
                    body.append(lines[i])
                    i += 1
                for n in range(start, end):
                    for b_line in body:
                        unrolled = re.sub(rf'\b{var}\b', str(n), b_line)
                        new_lines.append(unrolled)
                i += 1
                continue
        new_lines.append(line)
        i += 1
    return '\n'.join(new_lines)

def constant_folding(code):
    lines = code.split('\n')
    new_lines = []
    for line in lines:
        match = re.search(r'(\w+)\s*=\s*([0-9+\-*/ ]+);', line)
        if match:
            var, expr = match.groups()
            try:
                result = eval(expr)
                line = line.replace(expr, str(result))
            except:
                pass
        new_lines.append(line)
    return '\n'.join(new_lines)

def common_subexpression_elimination(code):
    lines = code.split('\n')
    expr_dict = {}
    new_lines = []
    for line in lines:
        match = re.match(r'\s*(\w+)\s*=\s*(.+);', line)
        if match:
            var, expr = match.groups()
            clean_expr = expr.replace(' ', '')
            if clean_expr in expr_dict:
                new_lines.append(f"{var} = {expr_dict[clean_expr]};")
            else:
                expr_dict[clean_expr] = var
                new_lines.append(line)
        else:
            new_lines.append(line)
    return '\n'.join(new_lines)

def optimize_java_code(code):
    code = dead_code_elimination(code)
    code = loop_unrolling(code)
    code = constant_folding(code)
    code = common_subexpression_elimination(code)
    return code
