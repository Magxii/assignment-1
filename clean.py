import pandas as pd


def clean(input1_file, input2_file):
    df1 = pd.read_csv(input1_file)
    df2 = pd.read_csv(input2_file)
    merged = pd.merge(df1,df2, left_on='respondent_id', right_on='id', how='inner')
    merged = merged.drop(columns=['id'])
    merged = merged.dropna()
    if 'job' in merged.columns:
        merged = merged[~merged['job'].str.contains('insurance', case=False, na=False)]
    return merged
    


if __name__ == '__main__':
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument('input1', help='Data file (CSV)')
    parser.add_argument('input2', help='Data file (CSV)')
    parser.add_argument('output', help='Cleaned data file (CSV)')
    args = parser.parse_args()

    cleaned = clean(args.input1, args.input2)
    cleaned.to_csv(args.output, index=False)
    print(f'Cleaned data saved to {args.output}')
    print(cleaned.shape)
