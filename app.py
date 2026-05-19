import os
import sys
import requests

def obtener_metricas_futbol():
    print("[+] Conectando de manera segura con football-data.org...")
    
    # 1. Validamos que la variable de entorno exista de forma segura
    token = os.getenv('API_KEY_PROYECTO')
    if not token:
        print("[-] ERROR CRÍTICO: La variable de entorno 'API_KEY_PROYECTO' no está configurada.")
        sys.exit(1)
        
    # 2. Configuración de URL (Competiciones principales) y Cabecera requerida por el proveedor
    url = "https://api.football-data.org/v4/competitions"
    headers = {
        "X-Auth-Token": token
    }
    
    try:
        # 3. Realizamos la consulta a la API con un tiempo de espera de 10 segundos
        response = requests.get(url, headers=headers, timeout=10)
        
        # Si la API responde con un error de autenticación o de servidor, saltará al bloque except
        response.raise_for_status()
        
        data = response.json()
        
        # 4. Procesamos y mostramos las métricas por pantalla de forma limpia
        print("\n=============================================")
        print("       REPORTE DE MÉTRICAS DE FÚTBOL         ")
        print("=============================================\n")
        
        competitions = data.get('competitions', [])
        print(f"[+] Conexión exitosa. Se encontraron {len(competitions)} competiciones disponibles.\n")
        
        print("Muestreo de algunas Competencias Activas:")
        print("---------------------------------------------")
        # Mostramos las primeras 5 ligas como muestra de métricas
        for comp in competitions[:5]:
            nombre = comp.get('name')
            codigo = comp.get('code', 'N/A')
            area = comp.get('area', {}).get('name', 'Global')
            print(f"• LIGA: {nombre} ({codigo}) - Región: {area}")
            
        print("\n[+] Procesamiento de métricas finalizado con éxito.")
        
    except requests.exceptions.HTTPError as e:
        # Captura errores de respuesta (por ejemplo, Token inválido o vencido)
        print(f"[-] ERROR INTERNO DE LA API: El servidor denegó el acceso. Verifica tu token.")
        if response.status_code == 401:
            print("    Detalle: Token no autorizado (401 Unauthorized).")
        sys.exit(1)
        
    except requests.exceptions.RequestException as e:
        # Captura fallos de red o caídas del servidor
        print(f"[-] ERROR DE RED: No se pudo establecer conexión con el servidor externo. {e}")
        sys.exit(1)

if __name__ == "__main__":
    obtener_metricas_futbol()
    # Terminamos exitosamente con código 0 para que Docker registre el 'Exited (0)'
    sys.exit(0)
