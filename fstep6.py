import pandas as pd
import numpy as np
import time
from concurrent.futures import ProcessPoolExecutor

# Função CPU-bound simulada (ex: cálculo pesado)
def heavy_compute(df_chunk: pd.DataFrame) -> pd.DataFrame:
    # Exemplo: criar coluna com soma de seno+coseno de cada valor
    df_chunk["processed"] = np.sin(df_chunk["value"]) + np.cos(df_chunk["value"])
    return df_chunk

def split_dataframe(df: pd.DataFrame, n_chunks: int):
    """Divide DataFrame em n pedaços"""
    chunk_size = len(df) // n_chunks
    return [df.iloc[i*chunk_size:(i+1)*chunk_size] for i in range(n_chunks)]

def main():
    # Criar DataFrame grande
    df = pd.DataFrame({"value": np.random.rand(1_000_000)})

    # Split em 4 pedaços
    chunks = split_dataframe(df, 4)

    start = time.time()
    with ProcessPoolExecutor(max_workers=4) as executor:
        results = list(executor.map(heavy_compute, chunks))
    end = time.time()

    # Concatenar resultados
    final_df = pd.concat(results)
    print(f"len resulta: {len(final_df)}")

    print(final_df.head())
    print(f"Processing took: {end - start:.2f} seconds")

if __name__ == "__main__":
    main()
