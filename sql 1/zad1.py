import pandas as pd
from sqlalchemy import create_engine
engine = create_engine ( 'sqlite:///filmy.db')
pliki = {'movies.csv':'movies',
         'links.csv':'links',
         'ratings.csv': 'ratings',
         'tags.csv': 'tags'}
print('Przesylanie')
for plik, tabela in pliki.items():
    try:
        df=pd.read_csv(plik)
        df.to_sql(tabela, engine, if_exists="replace", index=False)
        print(f"Sukces: {plik} -> tabela'{tabela}'")
    except Exception as e:
        print(f'Blad przy pliku {plik}: {e}')
        print('gotowe')