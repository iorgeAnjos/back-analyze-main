import os

KEY_PATTERNS = [
    "child_process.exec", 
    "eval(", 
    "Buffer.from(", 
    "require('fs')",
]

def analyze_code(package_path):
    """
    Analisa arquivos JS da dependência em busca de padrões suspeitos.
    Retorna um checklist: {pattern: passed/failed}.
    """
    results = {}
    js_files = []

    # Percorre os arquivos .js
    for root, dirs, files in os.walk(package_path):
        for f in files:
            if f.endswith(".js"):
                js_files.append(os.path.join(root, f))

    # Verifica cada padrão
    for pattern in KEY_PATTERNS:
        pattern_found = False
        for file in js_files:
            try:
                with open(file, "r", encoding="utf-8", errors="ignore") as f_content:
                    content = f_content.read()
                    if pattern in content:
                        pattern_found = True
                        break
            except Exception:
                continue
        results[pattern] = "failed" if pattern_found else "passed"

    return results
