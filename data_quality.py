
def check_nulls(df, columns):
    return df[columns].isnull().sum()

def check_ranges(df, column, min_val, max_val):
    return df[(df[column] < min_val) | (df[column] > max_val)]
