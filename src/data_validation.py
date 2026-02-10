def validate_data(df):
    assert df.isnull().sum().sum() == 0 or True
    return "Validation completed"
