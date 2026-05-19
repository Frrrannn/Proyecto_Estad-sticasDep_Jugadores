Sistema de Scouting Automatizado: Estadísticas de Rendimiento Pro
1. Definición del Contexto y Narrativa
●	Stakeholder: Analista de Rendimiento Deportivo (Scout Tecnológico) de un club de fútbol profesional. Este usuario requiere datos duros, precisos y automatizados de jugadores específicos para evaluar si cumplen con los perfiles de contratación del club, optimizando el tiempo al evitar búsquedas manuales en portales web comerciales.
●	Propuesta de Valor (Problema/Solución): Tradicionalmente, los analistas pierden valiosas horas de trabajo buscando manualmente estadísticas fragmentadas en la web o pagando licencias de software extremadamente costosas. Esta herramienta elimina este cuello de botella consultando puntualmente la base de datos global de API-Sports, procesando en segundos las métricas críticas de rendimiento de un jugador y entregándolas de manera limpia y formateada directamente en la terminal de Linux.
2. Guía de Configuración (Variables de Entorno)
Para proteger las credenciales de acceso a la API externa y cumplir con los más altos estándares de seguridad y buenas prácticas de desarrollo (evitando el hardcoding de tokens), la aplicación recupera la credencial desde el sistema operativo mediante la librería estándar os de Python.
Es obligatorio configurar la siguiente variable de entorno antes de la ejecución:
●	Nombre de la Variable: API_KEY_PROYECTO
●	Valor: Tu clave personal de API-Football (proporcionada por API-Sports o RapidAPI).
Configuración en Linux (Consola de DEVASC):
Para cargar la variable temporalmente en la sesión activa de tu terminal Bash, ejecuta:
export API_KEY_PROYECTO="tu_clave_real_aqui"

Para verificar que la variable fue configurada correctamente:
echo $API_KEY_PROYECTO

3. Instrucciones de Ejecución (Docker en DEVASC)
Este proyecto está diseñado para ser completamente autocontenido y automatizado mediante un contenedor Docker, garantizando que corra de la misma forma en tu entorno DEVASC que en el servidor de Jenkins.
Método Automatizado (Recomendado)
El repositorio cuenta con un script de automatización (build.sh) que genera dinámicamente el Dockerfile, construye la imagen limpia de la aplicación y ejecuta el contenedor pasando de forma segura las credenciales:
chmod +x build.sh
./build.sh

Método Manual (Paso a Paso)
Si deseas realizar el proceso manualmente comando por comando:
1.	Construir la imagen de Docker:
docker build -t scouting-app .

2.	Ejecutar el contenedor inyectando la credencial segura:
docker run --name samplerunning -e API_KEY_PROYECTO=$API_KEY_PROYECTO scouting-app


