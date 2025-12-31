import pandas as pd  

def clean_data(input_file, output_file):  
    df = pd.read_csv(input_file)

    print("========== DATA CLEANING REPORT ==========")

    initial_rows = len(df)
    print(f"Before cleaning: {initial_rows} rows")

    # Strip spaces everywhere
    df = df.map(lambda x: x.strip() if isinstance(x, str) else x)

    # Treat empty strings as NaN
    df.replace("", pd.NA, inplace=True)

    # Remove duplicates
    df_clean = df.drop_duplicates()
    duplicates_removed = initial_rows - len(df_clean)

    # Remove rows where ALL values are NaN or empty
    before_null_clean = len(df_clean)
    df_clean = df_clean.dropna(how="all")

    # OPTION 2: remove rows where ANY value is missing
    # uncomment if you want: 
    df_clean = df_clean.dropna(how="any")

    null_rows_removed = before_null_clean - len(df_clean)

    # Convert age like 23.0 -> 23
    if "age" in df_clean.columns:
        df_clean["age"] = df_clean["age"].astype("Int64")

    # Reset index
    df_clean = df_clean.reset_index(drop=True)

    # Save
    df_clean.to_csv(output_file, index=False)

    final_rows = len(df_clean)

    print(f"After cleaning: {final_rows} rows")
    print("-----------------------------------")
    print(f"{duplicates_removed} duplicate rows removed")
    print(f"{null_rows_removed} empty/null rows removed")
    print("Cleaned file saved successfully.")
    print(f"Output file: {output_file}")  


if __name__ == "__main__":  
    clean_data("dirty_data.csv", "output_clean.csv")