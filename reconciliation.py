
def reconcile_counts(df_source, df_target, key):
    return set(df_source[key]) - set(df_target[key])

def reconcile_aggregates(df1, df2, metric, tolerance=0.0001):
    diff = abs(df1[metric].sum() - df2[metric].sum())
    return diff <= tolerance * df1[metric].sum()
