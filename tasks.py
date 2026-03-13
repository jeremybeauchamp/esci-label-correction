from invoke import task


@task
def build_dataset(c):
    c.run(
        "python scripts/build_dataset.py --esci-repo=../esci-data/shopping_queries_dataset --out=./data/dataset.csv"
    )


@task
def run(c):
    c.run("python -m src.label_correction")


@task
def format(c):
    c.run("isort src scripts tasks.py")
    c.run("ruff format src scripts tasks.py")


@task
def lint(c):
    c.run("ruff check src scripts")
    c.run("ty check src scripts")
