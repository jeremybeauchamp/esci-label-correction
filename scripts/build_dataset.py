from argparse import ArgumentParser
from pathlib import Path

import pandas as pd

_QUERY_SUBSET = [
    "aa batteries 100 pack",
    "kodak photo paper 8.5 x 11 glossy",
    "dewalt 8v max cordless screwdriver kit, gyroscopic",
]


def build_dataset(repo: Path, dataset_out: Path):
    df_examples = pd.read_parquet(repo / "shopping_queries_dataset_examples.parquet")
    df_products = pd.read_parquet(repo / "shopping_queries_dataset_products.parquet")

    df_examples = df_examples.loc[df_examples["query"].isin(_QUERY_SUBSET)]

    df_examples_products = pd.merge(
        df_examples,
        df_products,
        how="left",
        left_on=["product_locale", "product_id"],
        right_on=["product_locale", "product_id"],
    )

    df_examples_products.to_csv(dataset_out)


if __name__ == "__main__":
    parser = ArgumentParser()
    _ = parser.add_argument("--esci-repo", default="../../esci-data", type=str)
    _ = parser.add_argument("--out", default="./data/dataset.csv", type=str)
    args = parser.parse_args()

    print(f"Building dataset from data in {args.esci_repo}")

    build_dataset(Path(args.esci_repo), Path(args.out))

    print(f"Dataset saved to {args.out}")
