# 🍎 CRUD de Frutas con Django y PostgreSQL

Sistema web para gestionar un inventario de frutas con operaciones CRUD completas (Crear, Leer, Actualizar, Eliminar).

## 📋 Requisitos Previos

- Python 3.8 o superior
- PostgreSQL 12 o superior
- pgAdmin (para ejecutar el script SQL)

## 🚀 Instalación y Configuración

### 1. Instalar Dependencias

Las dependencias ya están instaladas, pero si necesitas reinstalarlas:

```bash
pip install django psycopg2-binary
```

### 2. Configurar PostgreSQL

#### Opción A: Usando el Script SQL (Recomendado)

1. Abre **pgAdmin**
2. Conéctate a tu servidor PostgreSQL
3. Abre el archivo `crear_tablas_postgresql.sql`
4. Ejecuta primero la parte de creación de base de datos (líneas 1-9)
5. Luego conéctate a la base de datos `crud_frutas_db`
6. Ejecuta el resto del script para crear las tablas

#### Opción B: Usando Migraciones de Django

Si prefieres usar las migraciones de Django (requiere que la base de datos ya exista):

```bash
# Crear la base de datos manualmente en PostgreSQL primero
# Luego ejecutar:
python manage.py makemigrations
python manage.py migrate
```

### 3. Configurar Credenciales de PostgreSQL

Edita el archivo `crud_frutas/settings.py` y actualiza las credenciales de la base de datos si son diferentes:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'crud_frutas_db',
        'USER': 'postgres',          # Tu usuario de PostgreSQL
        'PASSWORD': 'postgres',      # Tu contraseña de PostgreSQL
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

### 4. Crear Superusuario (Opcional)

Para acceder al panel de administración de Django:

```bash
python manage.py createsuperuser
```

### 5. Ejecutar el Servidor

```bash
python manage.py runserver
```

El servidor estará disponible en: **http://127.0.0.1:8000/**

## 📱 Uso de la Aplicación

### Páginas Disponibles

- **Página Principal (Lista de Frutas)**: `http://127.0.0.1:8000/`
- **Crear Nueva Fruta**: `http://127.0.0.1:8000/crear/`
- **Editar Fruta**: `http://127.0.0.1:8000/editar/<id>/`
- **Eliminar Fruta**: `http://127.0.0.1:8000/eliminar/<id>/`
- **Panel de Administración**: `http://127.0.0.1:8000/admin/`

### Funcionalidades

✅ **Listar Frutas**: Ver todas las frutas registradas en una tabla organizada
✅ **Crear Fruta**: Agregar nuevas frutas al inventario
✅ **Editar Fruta**: Modificar información de frutas existentes
✅ **Eliminar Fruta**: Eliminar frutas del inventario con confirmación
✅ **Interfaz Moderna**: Diseño atractivo y responsivo con gradientes y animaciones

## 🗂️ Estructura del Proyecto

```
pruebaDjango/
├── crud_frutas/              # Configuración del proyecto Django
│   ├── settings.py          # Configuración principal
│   ├── urls.py              # URLs principales
│   └── wsgi.py
├── frutas/                   # Aplicación de frutas
│   ├── models.py            # Modelo de datos (Fruta)
│   ├── views.py             # Vistas del CRUD
│   ├── urls.py              # URLs de la app
│   ├── admin.py             # Configuración del admin
│   └── templates/           # Plantillas HTML
│       └── frutas/
│           ├── base.html
│           ├── lista_frutas.html
│           ├── crear_fruta.html
│           ├── editar_fruta.html
│           └── eliminar_fruta.html
├── manage.py                 # Script de gestión de Django
├── crear_tablas_postgresql.sql  # Script SQL para PostgreSQL
└── README.md                 # Este archivo
```

## 📊 Modelo de Datos

### Tabla: `frutas`

| Campo | Tipo | Descripción |
|-------|------|-------------|
| id | BIGSERIAL | Identificador único (clave primaria) |
| nombre | VARCHAR(100) | Nombre de la fruta |
| color | VARCHAR(50) | Color de la fruta |
| precio | NUMERIC(10,2) | Precio unitario |
| cantidad | INTEGER | Cantidad en stock |
| descripcion | TEXT | Descripción opcional |
| fecha_registro | TIMESTAMP | Fecha y hora de registro |

## 🎨 Características de la Interfaz

- **Diseño Moderno**: Gradientes púrpura y animaciones suaves
- **Responsive**: Se adapta a diferentes tamaños de pantalla
- **Mensajes de Confirmación**: Feedback visual para cada acción
- **Estado Vacío**: Mensaje amigable cuando no hay frutas
- **Confirmación de Eliminación**: Previene eliminaciones accidentales

## 🔧 Tecnologías Utilizadas

- **Backend**: Django 5.2.6
- **Base de Datos**: PostgreSQL
- **Frontend**: HTML5, CSS3
- **ORM**: Django ORM
- **Adaptador de BD**: psycopg2-binary

## 📝 Notas Importantes

1. Asegúrate de que PostgreSQL esté ejecutándose antes de iniciar el servidor
2. Las credenciales de la base de datos están en `settings.py`
3. El script SQL incluye datos de ejemplo para pruebas
4. La aplicación usa el idioma español y zona horaria America/New_York

## 🐛 Solución de Problemas

### Error de conexión a PostgreSQL
- Verifica que PostgreSQL esté ejecutándose
- Confirma las credenciales en `settings.py`
- Asegúrate de que la base de datos `crud_frutas_db` exista

### Error de migraciones
- Usa el script SQL proporcionado en lugar de migraciones
- O crea la base de datos manualmente antes de ejecutar `migrate`

### Puerto 8000 en uso
```bash
python manage.py runserver 8080
```

## 👨‍💻 Desarrollo

Para continuar desarrollando:

1. Activa tu entorno virtual (si usas uno)
2. Realiza cambios en los archivos
3. Reinicia el servidor para ver los cambios

## 📄 Licencia

Este proyecto es de código abierto y está disponible para uso educativo.
