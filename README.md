# Sistema de Scouting Automatizado: Competencias Globales Pro

## 1. Definición del Contexto y Narrativa
* **Stakeholder:** Analista de Rendimiento Deportivo (Scout Tecnológico) de un club de fútbol profesional. Este usuario requiere datos duros, precisos y automatizados de las competiciones y ligas activas en el mundo para planificar calendarios de observación y estructurar el mapa de reclutamiento del club, optimizando el tiempo al evitar búsquedas manuales en portales web comerciales.
* **Propuesta de Valor (Problema/Solución):** Tradicionalmente, los analistas pierden valiosas horas de trabajo buscando manualmente qué competencias están activas o qué ligas están disponibles en los servidores de datos. Esta herramienta elimina este cuello de botella consultando puntualmente la base de datos global de football-data.org, procesando en segundos las métricas críticas de las ligas disponibles y entregándolas de manera limpia y formateada directamente en la terminal de Linux.

## 2. Guía de Configuración (Variables de Entorno)
Para proteger las credenciales de acceso a la API externa y cumplir con los más altos estándares de seguridad y buenas prácticas de desarrollo (evitando el hardcoding de tokens), la aplicación recupera la credencial desde el sistema operativo mediante la librería estándar `os` de Python.

Es obligatorio配置urar la siguiente variable de entorno antes de la ejecución:
* **Nombre de la Variable:** `API_KEY_PROYECTO`
* **Valor:** Tu clave personal de autenticación proporcionada por football-data.org.

**Configuración en Linux (Consola de DEVASC):**
Para cargar la variable temporalmente en la sesión activa de tu terminal Bash, ejecuta:
```bash
export API_KEY_PROYECTO="tu_clave_real_aqui"
