import os
import sys

def setup_shared_folders():
    """
    Crea las carpetas necesarias para el sistema de imágenes compartidas
    y asegura que tengan los permisos adecuados.
    """
    # Obtener la ruta base del proyecto
    base_path = os.path.dirname(os.path.abspath(__file__))
    
    # Definir la ruta de la carpeta compartida
    shared_static_path = os.path.join(base_path, "shared_static")
    
    # Crear la carpeta principal si no existe
    if not os.path.exists(shared_static_path):
        os.makedirs(shared_static_path)
        print(f"Carpeta creada: {shared_static_path}")
    
    # Crear las subcarpetas necesarias
    subcarpetas = ["perfil", "portada", "publicaciones"]
    for subcarpeta in subcarpetas:
        subcarpeta_path = os.path.join(shared_static_path, subcarpeta)
        if not os.path.exists(subcarpeta_path):
            os.makedirs(subcarpeta_path)
            print(f"Subcarpeta creada: {subcarpeta_path}")
    
    print("Configuración de carpetas compartidas completada.")

if __name__ == "__main__":
    setup_shared_folders()