# OFEX — Gestión de Indicadores Estratégicos

Sistema de gestión y trazabilidad de los 46 indicadores estratégicos de la Oficina de Extensión — IDEXUD.

## Stack tecnológico
- **Backend:** FastAPI · Python 3.12 · Pydantic · Uvicorn
- **Base de datos:** PostgreSQL 15 · SQLAlchemy 2.0 · Alembic
- **Frontend:** React 18 · Vite 5 · Tailwind CSS · Axios
- **Infraestructura:** Docker Compose · Nginx

## Instalación y arranque

### Requisitos
- Docker y Docker Compose instalados en el servidor

### Pasos

```bash
# 1. Clonar / copiar la carpeta del proyecto
cd ofex-indicadores

# 2. Levantar todos los servicios
docker-compose up -d --build

# 3. Acceder en el navegador
http://localhost
```

El sistema carga automáticamente las 8 áreas y los 46 indicadores al primer arranque.

## Estructura del proyecto

```
ofex-indicadores/
├── backend/
│   ├── app/
│   │   ├── api/routes.py       # Endpoints FastAPI
│   │   ├── models/models.py    # Modelos SQLAlchemy
│   │   ├── schemas/schemas.py  # Esquemas Pydantic
│   │   ├── db/database.py      # Conexión PostgreSQL
│   │   └── main.py             # App FastAPI
│   ├── alembic/                # Migraciones de base de datos
│   ├── seed.py                 # Carga inicial de datos
│   └── requirements.txt
├── frontend/
│   └── src/
│       ├── pages/
│       │   ├── Home.jsx        # Resumen general
│       │   ├── AreaPage.jsx    # Lista de indicadores por área
│       │   └── IndicadorPage.jsx # Detalle + trazabilidad
│       ├── components/Layout.jsx  # Sidebar + navegación
│       └── utils/api.js        # Cliente Axios
├── nginx/nginx.conf
└── docker-compose.yml
```

## Funcionalidades

- Navegación por área → indicador
- Descripción completa de cada indicador con meta y frecuencia
- Registro libre de avances con:
  - Valor numérico (% o número entero según el indicador)
  - Descripción textual (para indicadores cualitativos)
  - Semáforo: En meta · En riesgo · Fuera de meta · Sin dato
  - Comentario / observaciones
  - Archivo adjunto como soporte (PDF, imagen, etc.)
- Línea de tiempo de trazabilidad por indicador
- Descarga de archivos soporte
- Eliminación de registros

## API

Documentación interactiva disponible en: `http://localhost:8000/docs`

## Áreas configuradas

1. Financiera (3 indicadores)
2. TI (5 indicadores)
3. PMO (6 indicadores)
4. Gestión Legal (6 indicadores)
5. Administrativa — Archivo de Gestión (7 indicadores)
6. Administrativa — Documental Digital (6 indicadores)
7. Administrativa — General (7 indicadores)
8. Dirección (6 indicadores)
