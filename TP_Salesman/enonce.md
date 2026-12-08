# Salesman · Vendeurs, clients et commandes

Tables : `salesman`, `customer`, `orders`  
Données : `donnees.sql`

1. Écrivez une requête SQL pour trouver les détails des vendeurs originaires de la ville « Paris » ou de la ville « Rome ». Renvoyez salesman_id, nom, ville, commission

2. Écrivez une requête SQL pour sélectionner les commandes comprises entre 500 et 4 000 (les valeurs de début et de fin sont incluses). Exclure les commandes pour les montants 948,50 et 1983,43. Renvoyez ord_no, purch_amt, ord_date, customer_id et salesman_id.

3. Écrivez une requête SQL pour localiser les vendeurs qui ne vivent pas dans la même ville que celle de leurs clients et qui ont reçu une commission de plus de 12 % de la part de l'entreprise. Nom du client de retour, ville du client, vendeur, ville du vendeur, commission.

```sql
INSERT INTO salesman (salesman_id, name, city, commission) VALUES
(5017, 'OJ Simpsons', 'Florida', 0.15)
```

4. Écrivez une requête SQL pour trouver les détails d'une commande. Renvoyez ord_no, ord_date, purch_amt, nom du client, grade, vendeur, commission.

5. Écrivez une instruction SQL pour joindre les tables salesman, customer et orders afin que la même colonne de chaque table apparaisse une fois et que seules les lignes relationnelles soient renvoyées

6. Écrivez une instruction SQL pour créer un rapport avec le nom du client, la ville, le numéro de commande, la date de la commande et le montant de la commande par ordre croissant en fonction de la date de la commande afin de déterminer si l'un des clients existants a passé une commande ou non

```
Nick Rimando	New York	70013	2012-04-25	3045.60
Julian Green	London	70012	2012-06-27	250.45
Brad Davis	New York	70005	2012-07-27	2400.60
Geoff Cameron	Berlin	70004	2012-08-17	110.50
Jozy Altidor	Moscow	70011	2012-08-17	75.29
Nick Rimando	New York	70008	2012-09-10	5760.00
Graham Zusi	California	70007	2012-09-10	948.50
Brad Guzan	London	70009	2012-09-10	270.65
Nick Rimando	New York	70002	2012-10-05	65.26
Graham Zusi	California	70001	2012-10-05	150.50
Fabian Johnson	Paris	70010	2012-10-10	1983.43
Geoff Cameron	Berlin	70003	2012-10-10	2480.40
```
