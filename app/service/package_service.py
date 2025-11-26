from app.models.queue_item import QueueItem
from app.utils.npm_utils import download_dependency
from app.utils.code_analyzer import analyze_code

def enqueue_dependencies(queue, data):
    package_json = data.get("package_json", {})
    dependencies = package_json.get("dependencies", {})
    for name, version in dependencies.items():
        queue.append(QueueItem(name, version))

def process_queue_items(queue):
    results = []
    for item in queue:
        if not item.processed:
            # 1️⃣ Baixar ou acessar código fonte da dependência
            code_path = download_dependency(item.name, item.version)

            # 2️⃣ Analisar código
            item.result = analyze_code(code_path)

            item.processed = True
        results.append({
            "name": item.name,
            "version": item.version,
            "result": item.result
        })
    return results

def get_result(queue):
    return [{"name": item.name, "version": item.version, "result": item.result} for item in queue]
