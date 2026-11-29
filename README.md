# Vivero Tlacuache (negocio ficticio)

Catálogo de plantas con base de datos en Django (SQLite).

## Cómo correrlo
```
python -m venv env
source env/bin/activate        # En Windows: env\Scripts\activate
pip install -r requirements.txt
python manage.py makemigrations tienda
python manage.py migrate
python manage.py cargar_datos
python manage.py createsuperuser
python manage.py runserver
```
- Sitio: http://127.0.0.1:8000/
- Panel para editar la base de datos: http://127.0.0.1:8000/admin/

## Tablas
- Categoria → Planta (una categoría tiene muchas plantas)
- Pedido → Planta (cada apartado descuenta existencias)
# vivero
