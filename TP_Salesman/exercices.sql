-- Exercice 1

SELECT salesman_id, name, city, commission
FROM salesman
WHERE city = 'Paris' OR city = 'Rome';

salesman_id	name	city	commission	
5002	Nail Knite	Paris	0.13	
5006	Mc Lyon	Paris	0.14	
5007	Paul Adam	Rome	0.13	

-- Exercice 2

SELECT ord_no, purch_amt, ord_date, customer_id, salesman_id 
FROM `orders` 
WHERE purch_amt BETWEEN 500 AND 4000 
AND purch_amt NOT IN (948.50, 1983.43);

ord_no	purch_amt	ord_date	customer_id	salesman_id	
70005	2400.60	2012-07-27	3007	5001	
70003	2480.40	2012-10-10	3009	5003	
70013	3045.60	2012-04-25	3002	5001	

-- Exercice 3

SELECT
    customer.cust_name,
    customer.city AS customer_city,
    salesman.name AS salesman_name,
    salesman.city AS salesman_city,
    salesman.commission
FROM customer
INNER JOIN salesman
    ON customer.salesman_id = salesman.salesman_id
WHERE customer.city <> salesman.city
AND salesman.commission > 0.12;


cust_name	customer_city	salesman_name	salesman_city	commission	
Graham Zusi	California	Nail Knite	Paris	0.13	
Julian Green	London	Nail Knite	Paris	0.13	
Jozy Altidor	Moscow	Paul Adam	Rome	0.13

--  Exercice 4 

SELECT
    orders.ord_no,
    orders.ord_date,
    orders.purch_amt,
    customer.cust_name,
    customer.grade,
    salesman.name AS salesman_name,
    salesman.commission
FROM orders
INNER JOIN customer
    ON orders.customer_id = customer.customer_id
INNER JOIN salesman
    ON orders.salesman_id = salesman.salesman_id;


ord_no	ord_date	purch_amt	cust_name	grade	salesman_name	commission	
70009	2012-09-10	270.65	Brad Guzan	NULL	Pit Alex	0.11	
70002	2012-10-05	65.26	Nick Rimando	100	James Hoog	0.15	
70004	2012-08-17	110.50	Geoff Cameron	100	Lauson Hen	0.12	
70005	2012-07-27	2400.60	Brad Davis	200	James Hoog	0.15	
70008	2012-09-10	5760.00	Nick Rimando	100	James Hoog	0.15	
70010	2012-10-10	1983.43	Fabian Johnson	300	Mc Lyon	0.14	
70003	2012-10-10	2480.40	Geoff Cameron	100	Lauson Hen	0.12	
70011	2012-08-17	75.29	Jozy Altidor	200	Paul Adam	0.13	
70013	2012-04-25	3045.60	Nick Rimando	100	James Hoog	0.15	
70001	2012-10-05	150.50	Graham Zusi	200	Nail Knite	0.13	
70007	2012-09-10	948.50	Graham Zusi	200	Nail Knite	0.13	
70012	2012-06-27	250.45	Julian Green	300	Nail Knite	0.13	

-- Exercice 5 

SELECT
    s.salesman_id,
    s.name,
    s.city,
    s.commission,
    c.customer_id,
    c.cust_name,
    c.grade,
    o.ord_no,
    o.purch_amt,
    o.ord_date
FROM salesman AS s
INNER JOIN customer AS c
    ON s.salesman_id = c.salesman_id
    AND s.city = c.city
INNER JOIN orders AS o
    ON c.customer_id = o.customer_id
    AND s.salesman_id = o.salesman_id;


salesman_id	name	city	commission	customer_id	cust_name	grade	ord_no	purch_amt	ord_date	
5005	Pit Alex	London	0.11	3001	Brad Guzan	NULL	70009	270.65	2012-09-10	
5001	James Hoog	New York	0.15	3002	Nick Rimando	100	70002	65.26	2012-10-05	
5001	James Hoog	New York	0.15	3007	Brad Davis	200	70005	2400.60	2012-07-27	
5001	James Hoog	New York	0.15	3002	Nick Rimando	100	70008	5760.00	2012-09-10	
5006	Mc Lyon	Paris	0.14	3004	Fabian Johnson	300	70010	1983.43	2012-10-10	
5001	James Hoog	New York	0.15	3002	Nick Rimando	100	70013	3045.60	2012-04-25	


-- Exercice 6 

SELECT
    c.cust_name,
    c.city,
    o.ord_no,
    o.ord_date,
    o.purch_amt
FROM customer AS c
LEFT JOIN orders AS o
    ON c.customer_id = o.customer_id
ORDER BY o.ord_date ASC;


cust_name	city	ord_no	ord_date   	purch_amt	
Nick Rimando	New York	70013	2012-04-25	3045.60	
Julian Green	London	70012	2012-06-27	250.45	
Brad Davis	New York	70005	2012-07-27	2400.60	
Jozy Altidor	Moscow	70011	2012-08-17	75.29	
Geoff Cameron	Berlin	70004	2012-08-17	110.50	
Brad Guzan	London	70009	2012-09-10	270.65	
Nick Rimando	New York	70008	2012-09-10	5760.00	
Graham Zusi	California	70007	2012-09-10	948.50	
Graham Zusi	California	70001	2012-10-05	150.50	
Nick Rimando	New York	70002	2012-10-05	65.26	
Fabian Johnson	Paris	70010	2012-10-10	1983.43	
Geoff Cameron	Berlin	70003	2012-10-10	2480.40	




-- 
