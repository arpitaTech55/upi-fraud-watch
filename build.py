import json
m = json.dumps(json.load(open("web/model.json")))
open("web/index.html", "w", encoding="utf-8").write(open("web/template.html", encoding="utf-8").read().replace("__MODEL__", m))
