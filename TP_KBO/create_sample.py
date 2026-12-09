import csv
import random
import shutil
from database import ROOT

SOURCE = ROOT / 'data'
DEST = ROOT / 'data_echantillon'
SAMPLE_SIZE = 20000

def copy_filtered(name, column, selected):
    count = 0
    with (SOURCE / name).open(encoding='utf-8-sig', newline='') as src, \
         (DEST / name).open('w', encoding='utf-8', newline='') as dst:
        reader = csv.DictReader(src)
        writer = csv.DictWriter(dst, fieldnames=reader.fieldnames)
        writer.writeheader()
        for row in reader:
            if row[column] in selected:
                writer.writerow(row)
                count += 1
    print(f'{name}: {count:,} lignes', flush=True)


def create_sample():
    required = ['enterprise', 'establishment', 'denomination', 'address', 'contact', 'activity', 'code']
    for name in required:
        if not (SOURCE / f'{name}.csv').is_file():
            raise FileNotFoundError(SOURCE / f'{name}.csv')
    DEST.mkdir(exist_ok=True)
    rng = random.Random(42)
    sample = []
    with (SOURCE / 'enterprise.csv').open(encoding='utf-8-sig', newline='') as src:
        for i, row in enumerate(csv.DictReader(src)):
            number = row['EnterpriseNumber']
            if i < SAMPLE_SIZE:
                sample.append(number)
            else:
                j = rng.randrange(i + 1)
                if j < SAMPLE_SIZE:
                    sample[j] = number
    enterprises = set(sample)
    copy_filtered('enterprise.csv', 'EnterpriseNumber', enterprises)
    entities = enterprises.copy()
    for name, key in [('establishment.csv', 'EstablishmentNumber'), ('branch.csv', 'Id')]:
        if not (SOURCE / name).exists():
            if (DEST / name).exists():
                (DEST / name).unlink()
            continue
        copy_filtered(name, 'EnterpriseNumber', enterprises)
        with (DEST / name).open(encoding='utf-8', newline='') as src:
            entities.update(row[key] for row in csv.DictReader(src))
    for name in ['denomination', 'address', 'contact', 'activity']:
        copy_filtered(f'{name}.csv', 'EntityNumber', entities)
    for name in ['code.csv', 'meta.csv']:
        if (SOURCE / name).exists():
            shutil.copyfile(SOURCE / name, DEST / name)
        elif (DEST / name).exists():
            (DEST / name).unlink()
    print('Échantillon créé.', flush=True)


if __name__ == '__main__':
    create_sample()
