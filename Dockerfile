# Usa una imagen base oficial de Python
FROM python:3.13-slim

# Establece el directorio de trabajo en el contenedor
WORKDIR /app

# Copia el archivo de dependencias
COPY requirements.txt .

# Instala las dependencias
RUN pip install --no-cache-dir -r requirements.txt

# Copia todo el código del proyecto al contenedor
COPY . .

# Expone el puerto 8000 para que sea accesible desde fuera del contenedor
EXPOSE 8000

# Comando para ejecutar la aplicación
# El flag --host 0.0.0.0 permite conexiones desde cualquier interfaz (localhost y DNS)
# El flag --port 8000 define el puerto
CMD ["fastapi", "run", "app/main.py", "--host", "0.0.0.0", "--port", "8000"]
