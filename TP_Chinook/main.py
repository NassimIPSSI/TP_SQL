from database import Session
from import_data import import_data
from exercices import *


def main():
    import_data()
    with Session() as session:
        exercices = [exercice_1, exercice_2, exercice_3, exercice_4,
                     exercice_5, exercice_6, exercice_7, exercice_8,
                     exercice_9, exercice_10, exercice_11, exercice_12]
        for numero, exercice in enumerate(exercices, 1):
            print(f'\nQuestion {numero}')
            resultat = exercice(session)
            if isinstance(resultat, list):
                for ligne in resultat:
                    print(*ligne, sep=' | ')
            else:
                print(resultat)


if __name__ == '__main__':
    main()
