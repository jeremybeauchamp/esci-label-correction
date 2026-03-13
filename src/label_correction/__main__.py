import pandas as pd

from .components import Config, create_chain
from .prepare_data import prepare_dataset

if __name__ == "__main__":
    cfg = Config()

    initial_df = pd.read_csv(cfg.dataset_path)
    df = prepare_dataset(initial_df)

    chain = create_chain(cfg)

    def process_row(row):
        res = chain.invoke(
            {
                "query": row["query"],
                "product_title": row["product_title"],
                "product_description": row["product_description"],
                "product_bullet_point": row["product_bullet_point"],
            }
        )

        return pd.Series(
            [res.is_match, res.corrected_query], index=["matching", "corrected_query"]
        )

    df[["matching", "corrected_query"]] = df.apply(process_row, axis=1)

    df.to_csv("raw_output.csv")

    final_df = df[["query_id", "product_id", "matching", "corrected_query"]]
    final_df.to_csv("output.csv")
