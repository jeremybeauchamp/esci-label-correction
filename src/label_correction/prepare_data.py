import pandas as pd


def prepare_dataset(df: pd.DataFrame) -> pd.DataFrame:
    subset_df = df.loc[
        df["esci_label"] == "E",
        [
            "query",
            "query_id",
            "product_id",
            "product_title",
            "product_description",
            "product_bullet_point",
        ],
    ]

    return subset_df
