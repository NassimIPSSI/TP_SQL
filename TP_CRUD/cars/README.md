## Lancement de l'application

### 1. Démarrer FastAPI

Dans le terminal :

```powershell
python -m uvicorn main:app --reload
```

- Application : http://127.0.0.1:8000
- Doc Swagger : http://127.0.0.1:8000/docs

### 2. Démarrer Django

Dans le deuxième terminal :

```powershell
python manage.py runserver 8001
```

- Admin Django : http://127.0.0.1:8001/admin/
