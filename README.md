# IP Address Table

Programa en Python 3 para analizar direcciones IPv4 y mostrar información de direccionamiento, como clase, máscara, prefijo, dirección de red, broadcast y rango de hosts.

## Requisitos

- Python 3
- Git
- `pip`
- Se recomienda usar un entorno virtual (`venv`)

## Descargar el repositorio

Clona el repositorio desde GitHub:

```bash
git clone https://github.com/iSgRuby/ip-address-table.git
```

Entra a la carpeta del proyecto:

```bash
cd ip-address-table
```

## Crear entorno virtual

Se recomienda crear un entorno virtual para instalar las dependencias del proyecto sin afectar el sistema.

```bash
python3 -m venv .venv
```

## Activar entorno virtual

### Linux / macOS / WSL

```bash
source .venv/bin/activate
```

### Windows PowerShell

```bash
.\.venv\Scripts\Activate
```

### Windows CMD

```bash
.\.venv\Scripts\activate.bat
```

Cuando el entorno esté activo, la terminal mostrará algo parecido a:

```bash
(.venv)
```

## Instalar dependencias

Con el entorno virtual activado, instala las dependencias:

```bash
pip install -r requirements.txt
```

## Ejecutar el programa

Ejecuta el programa con Python 3:

El programa recibe la IP como argumento de línea de comandos, ejecútalo así:

```bash
python src/main.py 192.39.42.13
```

## Ejemplo de uso

```bash
python src/main.py 192.39.42.13
```

Salida esperada aproximada:

```text
IP ingresada:          192.39.42.13
Clase:                 C
Máscara:               255.255.255.0
Prefijo:               /24
Dirección de red:      192.39.42.0
Primer host:           192.39.42.1
Último host:           192.39.42.254
Broadcast:             192.39.42.255
Total de direcciones:  256
Hosts utilizables:     254
```

## Desactivar entorno virtual

Cuando termines de trabajar, puedes desactivar el entorno virtual:

```bash
deactivate
```
