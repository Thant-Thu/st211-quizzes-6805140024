# Automated Software Testing: Lab Portfolio

Course: 192-211 Automated Software Testing, International College, Siam University.

Seven labs on Python testing with `pytest`, one package per lab.
Every test in this repository passes and checks real behaviour.

## Setup

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Run

```bash
pytest                          # everything
pytest lab01_fundamentals       # one lab
pytest -m smoke                 # only smoke tests
pytest -m "not slow"            # skip slow tests
```

## Labs

(Added lab by lab below.)
