## How to Use
add OPENAI_API_KEY in .env
create virtual environment

```bash
python -m venv .venv
```
install dependencies
```bash
pip install -r requirements.txt
```

enable virtual environment
```bash
source .venv/bin/activate
```
populate chroma DB (instruction below)

run project
```bash
python3 main.py
```

## Populating ChromaDB
from root of project, run
```bash
python3 -m scripts.rebuild_index
```
This should print "Indexed <n> chunks into chroma"
