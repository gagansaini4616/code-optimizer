import re
import time

def dead_code_elimination(code):
    print("\nStep 1: Dead Code Elimination..........")
    time.sleep(1)
    lines = code.split('\n')
    declared_vars = set()
    used_vars = set()

    for line in lines:
        decl_match = re.match(r'\s*(int|float|double|char)\s+([a-zA-Z_][a-zA-Z0-9_]*)', line)
        if decl_match:
            var_name = decl_match.group(2)
            declared_vars.add(var_name)

    for line in lines:
        decl_match = re.match(r'\s*(int|float|double|char)\s+([a-zA-Z_][a-zA-Z0-9_]*)', line)
        tokens = re.findall(r'\b([a-zA-Z_][a-zA-Z0-9_]*)\b', line)
        keywords = {'if', 'while', 'for', 'return', 'int', 'float', 'double', 'char', 'printf'}
        if decl_match:
            var_name = decl_match.group(2)
            tokens = [t for t in tokens if t != var_name]
        for token in tokens:
            if token not in keywords:
                used_vars.add(token)

    unused_vars = declared_vars - used_vars

    new_lines = []
    for line in lines:
        decl_match = re.match(r'\s*(int|float|double|char)\s+([a-zA-Z_][a-zA-Z0-9_]*)\s*(=.*)?;', line)
        if decl_match:
            var_name = decl_match.group(2)
            if var_name in unused_vars:
                print(f"Removing unused variable: {var_name}")
                continue
        new_lines.append(line)

    return '\n'.join(new_lines)

def loop_unrolling(code):
    print("\nStep 2: Loop Unrolling...........")
    time.sleep(1)
    lines = code.split('\n')
    new_lines = []
    i = 0
    while i < len(lines):
        line = lines[i]
        for_match = re.match(r'\s*for\s*\(\s*int\s+([a-zA-Z_]\w*)\s*=\s*(\d+)\s*;\s*\1\s*<\s*(\d+)\s*;\s*\1\+\+\s*\)\s*\{?', line)
        if for_match:
            var, start, end = for_match.groups()
            start = int(start)
            end = int(end)
            if end - start <= 5:
                print(f"Unrolling loop with variable {var} from {start} to {end - 1}")
                body = []
                i += 1
                while i < len(lines) and lines[i].strip() != '}':
                    body.append(lines[i])
                    i += 1
                for n in range(start, end):
                    for body_line in body:
                        unrolled_line = re.sub(r'\b' + re.escape(var) + r'\b', str(n), body_line)
                        new_lines.append(unrolled_line)
                i += 1 
                continue
        new_lines.append(line)
        i += 1
    return '\n'.join(new_lines)

def constant_folding(code):
    print("\nStep 3: Constant Folding.........")
    time.sleep(1)
    lines = code.split('\n')
    new_lines = []
    
    for line in lines:
        expr_match = re.search(r'([a-zA-Z_]\w*)\s*=\s*([0-9+\-*/ ]+);', line)
        if expr_match:
            var, expr = expr_match.groups()
            try:
                result = eval(expr)
                new_line = line.replace(expr, str(result))
                print(f"Folded expression: {expr} => {result}")
                new_lines.append(new_line)
                continue
            except:
                pass
        new_lines.append(line)
    
    return '\n'.join(new_lines)

def common_subexpression_elimination(code):
    print("\nStep 4: Common Subexpression Elimination.........")
    time.sleep(1)
    lines = code.split('\n')
    expr_dict = {}
    new_lines = []
    
    for line in lines:
        assign_match = re.match(r'\s*(?:int|float|double|char)\s+([a-zA-Z_]\w*)\s*=\s*(.+?)\s*;', line)
        if assign_match:
            var, expr = assign_match.groups()
            normalized_expr = re.sub(r'\s+', '', expr)
            if normalized_expr in expr_dict:
                new_line = f"int {var} = {expr_dict[normalized_expr]};"
                print(f"Replaced '{expr}' with '{expr_dict[normalized_expr]}'")
                new_lines.append(new_line)
            else:
                expr_dict[normalized_expr] = var
                new_lines.append(line)
        else:
            simple_assign = re.match(r'\s*([a-zA-Z_]\w*)\s*=\s*(.+?)\s*;', line)
            if simple_assign:
                var, expr = simple_assign.groups()
                normalized_expr = re.sub(r'\s+', '', expr)
                if normalized_expr in expr_dict:
                    new_line = f"{var} = {expr_dict[normalized_expr]};"
                    print(f"Replaced '{expr}' with '{expr_dict[normalized_expr]}'")
                    new_lines.append(new_line)
                else:
                    expr_dict[normalized_expr] = var
                    new_lines.append(line)
            else:
                new_lines.append(line)
    
    return '\n'.join(new_lines)

#  FINAL FUNCTION to be called from GUI
def optimize_c_code(code: str) -> str:
    print("Original code:\n")
    print(code)
    print("\nStarting optimizations...")
    optimized_code = dead_code_elimination(code)
    optimized_code = loop_unrolling(optimized_code)
    optimized_code = constant_folding(optimized_code)
    optimized_code = common_subexpression_elimination(optimized_code)
    print("\nOptimization complete.")
    return optimized_code
