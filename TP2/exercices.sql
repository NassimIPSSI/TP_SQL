-- Exercice 1

SELECT ville_nom_reel, ville_population_2012
FROM villes_france_free
ORDER BY ville_population_2012 DESC
LIMIT 10;


ville_nom_reel	ville_population_2012   	
Paris	2211000	
Marseille	851400	
Lyon	474900	
Toulouse	439600	
Nice	344900	
Nantes	283300	
Strasbourg	272100	
Montpellier	253000	
Bordeaux	235900	
Lille	225800	

-- Exercice 2 

SELECT ville_nom_reel, ville_surface
FROM villes_france_free
ORDER BY ville_surface ASC
LIMIT 50;


ville_nom_reel	ville_surface   	
Castelmoron-d'Albret	0.04	
Plessix-Balisson	0.08	
Vaudherland	0.09	
Lannoy	0.18	
Mallièvre	0.2	
Saint-Antoine	0.2	
La Ferrière-sur-Risle	0.24	
Sainte-Marie	0.28	
Bourg-le-Roi	0.36	
Mont-Louis	0.39	
Le Catelet	0.41	
Riverie	0.42	
La Roche-Bernard	0.43	
Châtelaudren	0.46	
Moncontour	0.48	
Sainte-Foy-la-Grande	0.51	
Monpazier	0.53	
Sassis	0.53	
Thuy	0.53	
Saint-Laurent-sur-Saône	0.53	
Bécherel	0.57	
Vieux-Port	0.57	
Fays-la-Chapelle	0.58	
Mont-Dauphin	0.58	
Saint-Jean-de-Losne	0.58	
Île-de-Sein	0.6	
Barfleur	0.6	
Saint-Thiébault	0.61	
Neufvillage	0.61	
Le Mêle-sur-Sarthe	0.62	
Schirrhoffen	0.63	
La Walck	0.68	
La Loge	0.68	
Le Pré-Saint-Gervais	0.7	
Couptrain	0.71	
Armenteule	0.71	
Sainte-Ruffine	0.71	
Margency	0.72	
Noës-près-Troyes	0.73	
Île-Molène	0.75	
Lugagnan	0.75	
Chêne-Sec	0.76	
Gouzangrez	0.77	
Piazzali	0.78	
Saint-Pantaléon	0.78	
Château-Verdun	0.79	
Estarvielle	0.82	
Trébons-de-Luchon	0.83	
Bourg-sous-Châtelet	0.84	
Locquénolé	0.85	

-- Exercice 3 

SELECT departement_code, departement_nom
FROM departement
WHERE departement_code LIKE '97%';


departement_code	departement_nom	
971	Guadeloupe	
972	Martinique	
973	Guyane	
974	Réunion	
976	Mayotte	

-- Exercice 4 

SELECT
    villes_france_free.ville_nom_reel,
    villes_france_free.ville_population_2012,
    d.departement_nom
FROM villes_france_free
INNER JOIN departement AS d
    ON villes_france_free.ville_departement = d.departement_code
ORDER BY villes_france_free.ville_population_2012 DESC
LIMIT 10;


ville_nom_reel	ville_population_2012   	departement_nom	
Paris	2211000	Paris	
Marseille	851400	Bouches-du-Rhône	
Lyon	474900	Rhône	
Toulouse	439600	Haute-Garonne	
Nice	344900	Alpes-Maritimes	
Nantes	283300	Loire-Atlantique	
Strasbourg	272100	Bas-Rhin	
Montpellier	253000	Hérault	
Bordeaux	235900	Gironde	
Lille	225800	Nord	

-- Exercice 5 

SELECT
    departement.departement_nom,
    departement.departement_code,
    COUNT(villes_france_free.ville_id) AS nombre_communes
FROM departement AS departement
LEFT JOIN villes_france_free AS villes_france_free
    ON departement.departement_code = villes_france_free.ville_departement
GROUP BY departement.departement_nom, departement.departement_code
ORDER BY nombre_communes DESC;


departement_nom	departement_code	nombre_communes   	
Pas-de-Calais	62	895	
Aisne	02	816	
Somme	80	782	
Seine-Maritime	76	745	
Moselle	57	730	
Côte-d'or	21	706	
Calvados	14	706	
Oise	60	693	
Eure	27	675	
Nord	59	650	
Marne	51	620	
Manche	50	601	
Meurthe-et-Moselle	54	594	
Doubs	25	594	
Haute-Garonne	31	589	
Saône-et-Loire	71	573	
Dordogne	24	557	
Pyrénées-Atlantiques	64	547	
Haute-Saône	70	545	
Jura	39	544	
Gironde	33	542	
Isère	38	533	
Bas-Rhin	67	527	
Vosges	88	515	
Seine-et-Marne	77	514	

-- Exercice 6 

SELECT
    d.departement_nom,
    SUM(v.ville_surface) AS superficie_totale
FROM departement AS d
INNER JOIN villes_france_free AS v
    ON d.departement_code = v.ville_departement
GROUP BY d.departement_nom, d.departement_code
ORDER BY superficie_totale DESC
LIMIT 10;


departement_nom	superficie_totale   	
Guyane	83531	
Gironde	9975.590021006763	
Landes	9242.600034713745	
Dordogne	9060.009986400604	
Côte-d'or	8763.209993898869	
Aveyron	8735.12000989914	
Saône-et-Loire	8574.689991354942	
Marne	8161.580004692078	
Puy-de-Dôme	7969.659985780716	
Pyrénées-Atlantiques	7644.760017037392	


-- Exercice 7

SELECT COUNT(*) AS nombre_villes
FROM villes_france_free
WHERE ville_nom LIKE 'SAINT%';

nombres_villes
4260	

-- Exercice 8

SELECT
    ville_nom,
    COUNT(*) AS nombre_occurrences
FROM villes_france_free
GROUP BY ville_nom
HAVING COUNT(*) > 1
ORDER BY nombre_occurrences DESC;


ville_nom	nombre_occurrences   	
SAINTE-COLOMBE	14	
SAINT-SAUVEUR	12	
BEAULIEU	11	
SAINTE-MARIE	11	
LE PIN	10	
SAINT-REMY	10	
SAINT-AUBIN	10	
SAINT-LOUP	10	
SAINT-SULPICE	10	
SAINT-PAUL	9	
SAINT-MARCEL	9	
SAINT-MICHEL	9	
SAINT-HILAIRE	9	
SAINT-MEDARD	9	
SAINT-CHRISTOPHE	9	
BEAUMONT	9	
SAINT-LEGER	8	
VERRIERES	8	
SAINT-PIERRE	8	
SAINT-JUST	8	
SAINTE-CROIX	8	
SAINTE-RADEGONDE	8	
SAINT-CLEMENT	8	
BRION	8	
SAINT-HIPPOLYTE	8	


-- Exercice 9

SELECT ville_nom_reel, ville_surface
FROM villes_france_free
WHERE ville_surface > (
    SELECT AVG(ville_surface)
    FROM villes_france_free
);


ville_nom_reel	ville_surface	
Péron	26.01	
Neuville-les-Dames	26.59	
Hotonnes	28.4	
Songieu	20.58	
Chazey-sur-Ain	21.95	
Culoz	19.36	
Marboz	40.14	
Foissiat	40.36	
Treffort-Cuisiat	39.41	
Saint-Étienne-du-Bois	28.38	
Hauteville-Lompnes	50.34	
Saint-Trivier-sur-Moignans	41.99	
Poncin	19.77	
Villereversure	17.45	
Saint-Martin-du-Mont	28.09	
Confrançon	18.17	
Saint-Didier-sur-Chalaronne	24.98	
Condeissiat	21.64	
Chalamont	32.88	
Le Plantay	19.96	
Versailleux	18.77	
Saint-André-de-Corcy	20.73	
Péronnas	17.55	
Saint-Jean-sur-Reyssouze	27.48	
Neuville-sur-Ain	19.79	


-- Exercice 10

SELECT
    d.departement_nom,
    SUM(v.ville_population_2012) AS population_totale
FROM departement AS d
INNER JOIN villes_france_free AS v
    ON d.departement_code = v.ville_departement
GROUP BY d.departement_nom, d.departement_code
HAVING SUM(v.ville_population_2012) > 2000000
ORDER BY population_totale DESC;


departement_nom	population_totale   	
Nord	2565600	
Paris	2211000	


-- Exercice 11

SELECT ville_id, ville_nom
FROM villes_france_free
WHERE ville_nom LIKE 'SAINT-%';


ville_id	ville_nom	
26100	SAINT-ABIT	
21426	SAINT-ABRAHAM	
32785	SAINT-ACHEUL	
5734	SAINT-ADJUTORY	
7998	SAINT-ADRIEN	
4249	SAINT-AFFRIQUE	
33291	SAINT-AFFRIQUE-LES-MONTAGNES	
7970	SAINT-AGATHON	
15761	SAINT-AGIL	
786	SAINT-AGNAN	
22402	SAINT-AGNAN	
29367	SAINT-AGNAN	
33166	SAINT-AGNAN	
35294	SAINT-AGNAN	
10288	SAINT-AGNAN-DE-CERNIERES	
9504	SAINT-AGNAN-EN-VERCORS	
5149	SAINT-AGNAN-LE-MALHERBE	
24395	SAINT-AGNAN-SUR-ERRE	
24279	SAINT-AGNAN-SUR-SARTHE	
6213	SAINT-AGNANT	
8086	SAINT-AGNANT-DE-VERSILLAT	
8256	SAINT-AGNANT-PRES-CROCQ	
8610	SAINT-AGNE	
15601	SAINT-AGNET	
14815	SAINT-AGNIN-SUR-BION	
