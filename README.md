# Perfil Estratigráfico

Una aplicación interactiva en Python para visualizar y analizar perfiles estratigráficos (capas de suelo). Permite agregar, editar y eliminar estratos con diferentes tipos de materiales, generando una representación gráfica del perfil geológico.

## Características

- 🎨 **Interfaz gráfica intuitiva** con Tkinter
- 📊 **Visualización gráfica** de perfiles estratigráficos
- ➕ **Agregar/Eliminar estratos** dinámicamente
- 🎯 **7 tipos de materiales predefinidos** con colores específicos
  - Roca Caliza Dura
  - Roca Caliza Media
  - Roca Caliza Suave
  - Coquera Vacía
  - Sascab Granular Húmedo
  - Arena Limosa Suave
  - Arcilla
- 📏 **Especificar espesor** de cada estrato en metros
- 📈 **Gráfico interactivo** con leyenda

## Requisitos

- Python 3.x
- tkinter (generalmente incluido con Python)
- matplotlib

## Instalación

1. Clona o descarga el proyecto:
```bash
git clone https://github.com/Jeem24/estratos-py.git
cd estratos
```

2. Instala las dependencias necesarias:
```bash
pip install matplotlib
```

## Uso

Ejecuta la aplicación con:

```bash
python estratos.py
```

### Pasos para usar:

1. **Agregar estratos**: Haz clic en el botón "Agregar Estrato" para añadir nuevas capas de suelo
2. **Seleccionar material**: Elige el tipo de material del listado desplegable para cada estrato
3. **Especificar espesor**: Ingresa el espesor en metros para cada capa
4. **Eliminar estratos**: Usa el botón "X" para eliminar un estrato específico
5. **Generar perfil**: Haz clic en "Generar Perfil" para visualizar el gráfico de la estratigrafía


## Estructura del código

- **`estratos.py`**: Archivo principal con la aplicación completa
  - Clase `PerfilSuelosApp`: Gestiona la interfaz gráfica y la lógica de la aplicación
  - `MATERIAL_COLORS`: Diccionario con colores hexadecimales para cada tipo de material


## Ejemplo de uso

1. Abrir la aplicación
2. Agregar 3 estratos:
   - Estrato 1: Roca Caliza Dura, 2.5 m
   - Estrato 2: Arena Limosa Suave, 1.0 m
   - Estrato 3: Arcilla, 3.0 m
3. Hacer clic en "Generar Perfil"
4. Se abrirá una ventana con el gráfico del perfil estratigráfico

## Capturas de pantalla

### Examples
![Example](Example1.png)

![Example](Example2.png)


## Author

Jesus Escalante

## Licencia

MIT

## Notas

- Los espesores deben ser valores numéricos positivos
- Se pueden simular perfiles con múltiples capas de los mismos materiales
- Los colores de cada material están predefinidos para una mejor visualización
