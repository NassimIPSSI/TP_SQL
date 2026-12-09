from database import Session, MODE, DB_PATH, DATA_DIR
from time import perf_counter
from import_data import prepare_database
from exercices import exercice_1, exercice_2, exercice_3, exercice_4, exercice_5, exercice_6

def main():    
    print(f"Mode: {MODE} | Base: {DB_PATH.name} | CSV: {DATA_DIR.name}")
    prepare_database()
    with Session() as session:
        for number, exercice in enumerate([exercice_1, exercice_2, exercice_3,
                                           exercice_4, exercice_5, exercice_6], 1):
            print(f'\n exercice {number}')
            start = perf_counter()
            result = exercice(session)
            print(f"Temps de calcul: {perf_counter() - start:.3f} s")
            if result is None:
                print('Impossible de terminer : activity.csv manquant.')
            elif number == 6:
                for label, rows in result:
                    print(label)
                    for row in rows:
                        print(row[3])
            else:
                for row in result[:20]:
                    print(*row, sep=' : ')
                print(f'Nombres total de résultat{len(result)}')

if __name__ == '__main__':
    main()
