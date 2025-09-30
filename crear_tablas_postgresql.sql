-- Script SQL para crear la base de datos y tablas en PostgreSQL
-- Ejecutar este script desde pgAdmin

-- 1. Crear la base de datos (ejecutar primero conectado a la base de datos postgres)
CREATE DATABASE crud_frutas_db
    WITH 
    OWNER = postgres
    ENCODING = 'UTF8'
    LC_COLLATE = 'Spanish_Spain.1252'
    LC_CTYPE = 'Spanish_Spain.1252'
    TABLESPACE = pg_default
    CONNECTION LIMIT = -1;

-- 2. Conectarse a la base de datos crud_frutas_db y ejecutar lo siguiente:

-- Tabla para las frutas
CREATE TABLE frutas (
    id BIGSERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    color VARCHAR(50) NOT NULL,
    precio NUMERIC(10, 2) NOT NULL,
    cantidad INTEGER NOT NULL,
    descripcion TEXT,
    fecha_registro TIMESTAMP WITH TIME ZONE NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- Índice para mejorar búsquedas por nombre
CREATE INDEX idx_frutas_nombre ON frutas(nombre);

-- Índice para mejorar búsquedas por color
CREATE INDEX idx_frutas_color ON frutas(color);

-- Comentarios en las columnas para documentación
COMMENT ON TABLE frutas IS 'Tabla para almacenar el inventario de frutas';
COMMENT ON COLUMN frutas.id IS 'Identificador único de la fruta';
COMMENT ON COLUMN frutas.nombre IS 'Nombre de la fruta';
COMMENT ON COLUMN frutas.color IS 'Color de la fruta';
COMMENT ON COLUMN frutas.precio IS 'Precio unitario de la fruta';
COMMENT ON COLUMN frutas.cantidad IS 'Cantidad en stock';
COMMENT ON COLUMN frutas.descripcion IS 'Descripción opcional de la fruta';
COMMENT ON COLUMN frutas.fecha_registro IS 'Fecha y hora de registro de la fruta';

-- Datos de ejemplo (opcional)
INSERT INTO frutas (nombre, color, precio, cantidad, descripcion) VALUES
('Manzana', 'Rojo', 2.50, 100, 'Manzana roja fresca y jugosa'),
('Banana', 'Amarillo', 1.80, 150, 'Banana madura rica en potasio'),
('Naranja', 'Naranja', 2.00, 120, 'Naranja dulce y jugosa'),
('Uva', 'Verde', 3.50, 80, 'Uvas verdes sin semilla'),
('Fresa', 'Rojo', 4.00, 60, 'Fresas frescas de temporada');

-- Verificar que los datos se insertaron correctamente
SELECT * FROM frutas ORDER BY nombre;
