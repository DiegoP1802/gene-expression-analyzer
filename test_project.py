from project import load_csv, ask_columns, ask_groupby, calculate_mean
# for using fixtures like monkeypatch and tmp_path to create temporal test files and introducing test inputs
import pytest
import pandas as pd #to verify df format and define some test df

def test_load_csv(monkeypatch, tmp_path):
    #tests for non existing, wrong format and empty files
    monkeypatch.setattr('builtins.input', lambda _: "no_exist.csv")
    assert load_csv() is None

    monkeypatch.setattr('builtins.input', lambda _: "wrong_format.png")
    assert load_csv() is None

    empty_file = tmp_path / 'empty.csv'
    empty_file.touch()
    monkeypatch.setattr('builtins.input', lambda _: str(empty_file))
    assert load_csv() is None

    #test for a valid file
    csv_cont = 'AR;ER;PgR;Subtype\n7,46772;9,60737;7,16491;Basal\n7,6675;10,1134;8,39053;Basal'
    temp_file = tmp_path / 'valid.csv'
    temp_file.write_text(csv_cont)

    monkeypatch.setattr('builtins.input', lambda _: str(temp_file))
    data_frame = load_csv()
    assert isinstance(data_frame, pd.DataFrame)
    assert data_frame['AR'].iloc[0] == 7.46772

@pytest.fixture
def sample_df(): #reusable function to get a valid data_frame
    return pd.DataFrame({'AR': [1,2,3],'subtype': ['A','B','C']})

def test_ask_columns(monkeypatch, sample_df):
    #tets for no columns entered and invalid columns entered
    monkeypatch.setattr('builtins.input', lambda _: '')
    assert ask_columns(sample_df, 'prompt') is None

    monkeypatch.setattr('builtins.input', lambda _: 'PgR, Accession')
    assert ask_columns(sample_df, 'prompt') is None

    #tets for one, multiple and mixed valid columns
    monkeypatch.setattr('builtins.input', lambda _: 'AR')
    assert ask_columns(sample_df, 'prompt') == ['AR']

    monkeypatch.setattr('builtins.input', lambda _: 'AR, subtype')
    assert ask_columns(sample_df, 'prompt') == ['AR', 'subtype']

    monkeypatch.setattr('builtins.input', lambda _: 'ER, subtype')
    assert ask_columns(sample_df, 'prompt') == ['subtype']


def test_ask_groupby(monkeypatch, sample_df):
    #test for asking grouping columns 'yes' and 'no'
    monkeypatch.setattr('builtins.input', lambda _: 'n')
    assert ask_groupby(sample_df) is None

    monkeypatch.setattr('builtins.input', lambda _: 'y')
    assert ask_groupby(sample_df) is ask_columns(sample_df, 'prompt')


def test_calculate_mean(monkeypatch, sample_df):
    inputs = iter(['AR, subtype', 'y', 'subtype'])
    monkeypatch.setattr('builtins.input', lambda _: next(inputs))
    assert calculate_mean(sample_df)['AR'].iloc[0] == 1

    inputs = iter(['AR, subtype', 'n'])
    monkeypatch.setattr('builtins.input', lambda _: next(inputs))
    assert calculate_mean(sample_df).loc['AR'] == 2
