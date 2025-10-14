import os
import subprocess
import sys
import time
import signal
import shutil
import threading

# Rutas de los proyectos
SOCIALNURR_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "socialnurr")
NURR_GO_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "NURR-GO", "backend")

# Ruta compartida para imágenes
SHARED_IMAGES_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "shared_static")

# Crear directorio compartido si no existe
if not os.path.exists(SHARED_IMAGES_PATH):
    os.makedirs(SHARED_IMAGES_PATH)
    print(f"Directorio compartido creado en: {SHARED_IMAGES_PATH}")

# Crear enlaces simbólicos para compartir imágenes
def setup_shared_images():
    # Asegurar que existan los directorios de destino
    socialnurr_static = os.path.join(SOCIALNURR_PATH, "static")
    nurr_go_static = os.path.join(NURR_GO_PATH, "static")
    
    if not os.path.exists(socialnurr_static):
        os.makedirs(socialnurr_static)
    
    if not os.path.exists(nurr_go_static):
        os.makedirs(nurr_go_static)
    
    # Crear subdirectorios compartidos para diferentes tipos de imágenes
    shared_dirs = ["perfil", "portada", "publicaciones"]
    
    for dir_name in shared_dirs:
        shared_dir_path = os.path.join(SHARED_IMAGES_PATH, dir_name)
        if not os.path.exists(shared_dir_path):
            os.makedirs(shared_dir_path)
            print(f"Creado directorio compartido: {shared_dir_path}")
        
        # Crear enlaces simbólicos en ambos proyectos
        socialnurr_link = os.path.join(socialnurr_static, dir_name)
        nurr_go_link = os.path.join(nurr_go_static, dir_name)
        
        # Eliminar enlaces existentes si los hay
        if os.path.exists(socialnurr_link):
            if os.path.islink(socialnurr_link):
                os.unlink(socialnurr_link)
            else:
                shutil.rmtree(socialnurr_link)
        
        if os.path.exists(nurr_go_link):
            if os.path.islink(nurr_go_link):
                os.unlink(nurr_go_link)
            else:
                shutil.rmtree(nurr_go_link)
        
        # Crear enlaces simbólicos
        try:
            # En Windows, necesitamos privilegios de administrador o habilitar los enlaces simbólicos
            if sys.platform == "win32":
                # Intentar crear enlaces simbólicos (requiere privilegios elevados o Developer Mode)
                try:
                    os.symlink(shared_dir_path, socialnurr_link, target_is_directory=True)
                    os.symlink(shared_dir_path, nurr_go_link, target_is_directory=True)
                    print(f"Enlaces simbólicos creados para {dir_name}")
                except OSError as e:
                    print(f"Error al crear enlaces simbólicos: {e}")
                    print("Alternativa: copiando directorios en lugar de crear enlaces")
                    # Alternativa: copiar directorios
                    if not os.path.exists(socialnurr_link):
                        os.makedirs(socialnurr_link)
                    if not os.path.exists(nurr_go_link):
                        os.makedirs(nurr_go_link)
                    print(f"IMPORTANTE: Los archivos no se sincronizarán automáticamente. Deberás ejecutar este script cada vez que quieras sincronizar.")
            else:
                # En Linux/Mac es más sencillo
                os.symlink(shared_dir_path, socialnurr_link)
                os.symlink(shared_dir_path, nurr_go_link)
                print(f"Enlaces simbólicos creados para {dir_name}")
        except Exception as e:
            print(f"Error al configurar directorios compartidos: {e}")

# Función para sincronizar archivos (alternativa a enlaces simbólicos)
def sync_directories():
    shared_dirs = ["perfil", "portada", "publicaciones"]
    
    for dir_name in shared_dirs:
        shared_dir_path = os.path.join(SHARED_IMAGES_PATH, dir_name)
        socialnurr_dir = os.path.join(SOCIALNURR_PATH, "static", dir_name)
        nurr_go_dir = os.path.join(NURR_GO_PATH, "static", dir_name)
        
        # Asegurar que existan los directorios
        for dir_path in [shared_dir_path, socialnurr_dir, nurr_go_dir]:
            if not os.path.exists(dir_path):
                os.makedirs(dir_path)
        
        # Copiar archivos del directorio compartido a los proyectos
        for filename in os.listdir(shared_dir_path):
            src_file = os.path.join(shared_dir_path, filename)
            if os.path.isfile(src_file):
                # Copiar a socialnurr
                dst_file = os.path.join(socialnurr_dir, filename)
                shutil.copy2(src_file, dst_file)
                
                # Copiar a nurr-go
                dst_file = os.path.join(nurr_go_dir, filename)
                shutil.copy2(src_file, dst_file)
    
    print("Sincronización de archivos completada")

# Función para ejecutar un proyecto
def run_project(project_path, command, project_name):
    os.chdir(project_path)
    print(f"Iniciando {project_name}...")
    process = subprocess.Popen(command, shell=True)
    return process

# Función para monitorear cambios en directorios y sincronizar
def monitor_and_sync():
    while True:
        sync_directories()
        time.sleep(5)  # Verificar cada 5 segundos

# Manejador para detener todos los procesos al salir
def signal_handler(sig, frame):
    print("\nDeteniendo todos los proyectos...")
    for process in processes:
        if process.poll() is None:  # Si el proceso sigue en ejecución
            process.terminate()
    sys.exit(0)

if __name__ == "__main__":
    # Configurar directorios compartidos
    setup_shared_images()
    
    # Registrar manejador de señales
    signal.signal(signal.SIGINT, signal_handler)
    
    # Iniciar hilo para monitorear y sincronizar archivos
    sync_thread = threading.Thread(target=monitor_and_sync, daemon=True)
    sync_thread.start()
    
    # Comandos para ejecutar los proyectos
    socialnurr_cmd = f"{sys.executable} main.py"
    nurr_go_cmd = f"{sys.executable} main.py"
    
    # Lista para almacenar los procesos
    processes = []
    
    # Ejecutar SocialNURR
    socialnurr_process = run_project(SOCIALNURR_PATH, socialnurr_cmd, "SocialNURR")
    processes.append(socialnurr_process)
    
    # Ejecutar NURR-GO
    nurr_go_process = run_project(NURR_GO_PATH, nurr_go_cmd, "NURR-GO")
    processes.append(nurr_go_process)
    
    print("\nAmbos proyectos están en ejecución.")
    print("SocialNURR está disponible en: http://localhost:8001")
    print("NURR-GO está disponible en: http://localhost:8080")
    print("\nPresiona Ctrl+C para detener ambos proyectos.")
    
    # Mantener el script en ejecución
    try:
        for process in processes:
            process.wait()
    except KeyboardInterrupt:
        pass