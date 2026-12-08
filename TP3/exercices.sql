-- Exercice 1

SELECT *
FROM client
WHERE prenom = 'Muriel'
AND password = SHA1('test11');


11	Muriel	Dupuis	muriel@example.com	Paris	100c4e57374fc998e57164d4c0453bd3a4876a58	

-- Exercice 2

127.0.0.1/tp3_commandes/commande_ligne/		http://localhost/phpmyadmin/index.php?route=/database/sql&db=tp3_commandes

   Affichage des lignes 0 - 18 (total de 19, traitement en 0,0008 seconde(s).)


SELECT
    nom,
    COUNT(DISTINCT commande_id) AS nombre_commandes
FROM commande_ligne
GROUP BY nom
HAVING COUNT(DISTINCT commande_id) > 1;

nom	nombre_commandes	
Produit 00	2	
Produit 07	2	
Produit 12	2	
Produit 2E	2	
Produit 3C	2	
Produit 52	2	
Produit 67	3	
Produit 6D	4	
Produit 78	2	
Produit 8A	2	
Produit 93	2	
Produit 95	2	
Produit C4	2	
Produit D6	2	
Produit D9	2	
Produit DD	2	
Produit DE	2	
Produit E1	2	
Produit FC	2	

-- Exercice 3

SELECT
    nom,
    COUNT(DISTINCT commande_id) AS nombre_commandes,
    GROUP_CONCAT(DISTINCT commande_id ORDER BY commande_id) AS commandes
FROM commande_ligne
GROUP BY nom
HAVING COUNT(DISTINCT commande_id) > 1;


nom	nombre_commandes	commandes	
Produit 00	2	5,14	
Produit 07	2	4,10	
Produit 12	2	12,18	
Produit 2E	2	16,46	
Produit 3C	2	31,36	
Produit 52	2	15,42	
Produit 67	3	15,17,26	
Produit 6D	4	23,29,40,41	
Produit 78	2	2,4	
Produit 8A	2	23,41	
Produit 93	2	28,47	
Produit 95	2	22,32	
Produit C4	2	20,46	
Produit D6	2	7,33	
Produit D9	2	3,7	
Produit DD	2	20,25	
Produit DE	2	32,48	
Produit E1	2	6,22	
Produit FC	2	10,21	

-- Exercice 4

UPDATE commande_ligne
SET prix_total = ROUND(prix_unitaire * quantite, 2);

-- Affichage mofif
SELECT id, nom, quantite, prix_unitaire, prix_total
FROM commande_ligne
LIMIT 5;
id	nom	quantite	prix_unitaire	prix_total	
1	Produit 19	3	49.57	148.71	
2	Produit 92	4	81.24	324.96	
3	Produit 68	2	17.48	34.96	
4	Produit 53	4	83.69	334.76	
5	Produit 78	6	5.99	35.94	


-- Exercice 5

SELECT
    co.id,
    co.date_achat,
    cl.prenom,
    cl.nom,
    ROUND(SUM(l.prix_total), 2) AS montant_total
FROM commande AS co
INNER JOIN client AS cl
    ON co.client_id = cl.id
INNER JOIN commande_ligne AS l
    ON co.id = l.commande_id
GROUP BY co.id, co.date_achat, cl.prenom, cl.nom;


id	date_achat	prenom	nom	montant_total	
1	2019-01-01	Arnaude	Vallee	508.63	
2	2019-01-03	Gustave	Collin	370.70	
3	2019-01-04	Muriel	Dupuis	132.37	
4	2019-01-07	Olivier	Riou	2090.18	
5	2019-01-08	Patrick	Saunier	954.22	
6	2019-01-09	Lucas	Jung	764.37	
7	2019-01-10	Valentin	Vespasien	1111.64	
8	2019-01-11	Lucas	Jung	1000.08	
9	2019-01-11	Christiane	Riou	1129.30	
10	2019-01-13	Fabrice	Foucher	1063.17	
11	2019-01-14	Emilien	Camus	97.00	
12	2019-01-15	Manon	Durand	482.45	
13	2019-01-16	Amaury	Payet	451.94	
14	2019-01-16	Olivier	Riou	1223.32	
15	2019-01-17	Gustave	Collin	1646.31	
16	2019-01-18	Maris	Buisson	136.40	
17	2019-01-19	Manon	Durand	1285.81	
18	2019-01-20	Patrick	Saunier	1061.92	
19	2019-01-21	Gustave	Collin	907.20	
20	2019-01-22	Patrick	Saunier	1169.15	
21	2019-01-23	Patrick	Saunier	510.07	
22	2019-01-25	Maris	Buisson	1928.59	
23	2019-01-27	Emilien	Camus	995.76	
24	2019-01-29	Christiane	Riou	238.99	
25	2019-02-01	Manon	Durand	472.82	

-- Exercice 6

UPDATE commande AS co
SET cache_prix_total = (
    SELECT ROUND(SUM(l.prix_total), 2)
    FROM commande_ligne AS l
    WHERE l.commande_id = co.id
);

-- Affichage de la modif
SELECT id, cache_prix_total
FROM commande;


id	cache_prix_total	
1	508.63	
2	370.7	
3	132.37	
4	2090.18	
5	954.22	
6	764.37	
7	1111.64	
8	1000.08	
9	1129.3	
10	1063.17	
11	97	
12	482.45	
13	451.94	
14	1223.32	
15	1646.31	
16	136.4	
17	1285.81	
18	1061.92	
19	907.2	
20	1169.15	
21	510.07	
22	1928.59	
23	995.76	
24	238.99	
25	472.82	

-- Exercice 7

SELECT
    YEAR(date_achat) AS annee,
    MONTH(date_achat) AS mois,
    ROUND(SUM(cache_prix_total), 2) AS montant_total
FROM commande
GROUP BY YEAR(date_achat), MONTH(date_achat)
ORDER BY annee, mois;


annee   	mois   	montant_total	
2019	1	21259.57	
2019	2	18616.68	

-- Exercice 8

SELECT
    cl.id,
    cl.prenom,
    cl.nom,
    ROUND(SUM(co.cache_prix_total), 2) AS montant_total
FROM client AS cl
INNER JOIN commande AS co
    ON cl.id = co.client_id
GROUP BY cl.id, cl.prenom, cl.nom
ORDER BY montant_total DESC
LIMIT 10;


id	prenom	nom	montant_total   	
2	Valentin	Vespasien	5988.18	
17	Patrick	Saunier	3695.36	
3	Gustave	Collin	3625.17	
6	Olivier	Riou	3313.50	
7	Lucas	Jung	3108.41	
12	Christiane	Riou	2886.40	
9	Manon	Durand	2241.08	
8	Maurice	Huet	2182.06	
15	Maris	Buisson	2064.99	
13	Jacinthe	Langlois	1942.59	

-- Exercice 9

SELECT
    date_achat,
    ROUND(SUM(cache_prix_total), 2) AS montant_total
FROM commande
GROUP BY date_achat
ORDER BY date_achat ASC;


date_achat   	montant_total	
2019-01-01	508.63	
2019-01-03	370.70	
2019-01-04	132.37	
2019-01-07	2090.18	
2019-01-08	954.22	
2019-01-09	764.37	
2019-01-10	1111.64	
2019-01-11	2129.38	
2019-01-13	1063.17	
2019-01-14	97.00	
2019-01-15	482.45	
2019-01-16	1675.26	
2019-01-17	1646.31	
2019-01-18	136.40	
2019-01-19	1285.81	
2019-01-20	1061.92	
2019-01-21	907.20	
2019-01-22	1169.15	
2019-01-23	510.07	
2019-01-25	1928.59	
2019-01-27	995.76	
2019-01-29	238.99	
2019-02-01	472.82	
2019-02-02	1146.81	
2019-02-03	673.65	


-- Exercice 10

ALTER TABLE commande
ADD COLUMN category INT;


-- Exercice 11

UPDATE commande
SET category = CASE
    WHEN cache_prix_total < 200 THEN 1
    WHEN cache_prix_total < 500 THEN 2
    WHEN cache_prix_total <= 1000 THEN 3
    ELSE 4
END;

-- Affichage de la modif

SELECT
    category,
    COUNT(*) AS nombre_commandes
FROM commande
GROUP BY category
ORDER BY category;


category   	nombre_commandes	
1	6	
2	7	
3	19	
4	16	

-- Exercice 12

CREATE TABLE commande_category (
    id INT PRIMARY KEY,
    description VARCHAR(255) NOT NULL
);


-- Exercice 13

INSERT INTO commande_category (id, description)
VALUES
    (1, 'Moins de 200 euros'),
    (2, 'De 200 a moins de 500 euros'),
    (3, 'De 500 a 1000 euros'),
    (4, 'Plus de 1000 euros');

-- Affichage de l'ajout

SELECT *
FROM commande_category;


id	description	
1	Moins de 200 euros	
2	De 200 a moins de 500 euros	
3	De 500 a 1000 euros	
4	Plus de 1000 euros	


-- Exercice 14

DELETE FROM commande_ligne
WHERE commande_id IN (
    SELECT id
    FROM commande
    WHERE date_achat < '2019-02-01'
);


DELETE FROM commande
WHERE date_achat < '2019-02-01';

-- Affichage suppression

SELECT COUNT(*) FROM commande;
24

SELECT COUNT(*) FROM commande_ligne;
62	

