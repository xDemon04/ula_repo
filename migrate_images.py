import os
import shutil
import sys
from shared_images_config import (
    SHARED_PROFILE_IMAGES,
    SHARED_COVER_IMAGES,
    SHARED_PUBLICATION_IMAGES
)

def ensure_directories():
    """Asegura que los directorios compartidos existan"""
    os.makedirs(SHARED_PROFILE_IMAGES, exist_ok=True)
    os.makedirs(SHARED_COVER_IMAGES, exist_ok=True)
    os.makedirs(SHARED_PUBLICATION_IMAGES, exist_ok=True)
    print("✅ Directorios compartidos creados/verificados")

def migrate_images_from_app(app_name, source_dir, target_dir):
    """Migra imágenes desde un directorio de una aplicación al directorio compartido"""
    if not os.path.exists(source_dir):
        print(f"⚠️ El directorio {source_dir} no existe. Saltando...")
        return 0
    
    count = 0
    for filename in os.listdir(source_dir):
        source_path = os.path.join(source_dir, filename)
        target_path = os.path.join(target_dir, filename)
        
        # Si el archivo ya existe en el destino, verificar si es diferente
        if os.path.exists(target_path):
            print(f"⚠️ El archivo {filename} ya existe en el directorio compartido. Verificando...")
            # Si son diferentes, guardar con un nombre modificado
            if not files_are_identical(source_path, target_path):
                base, ext = os.path.splitext(filename)
                new_filename = f"{base}_{app_name}{ext}"
                target_path = os.path.join(target_dir, new_filename)
                shutil.copy2(source_path, target_path)
                print(f"📝 Archivo {filename} copiado como {new_filename} (contenido diferente)")
                count += 1
            else:
                print(f"✓ Archivo {filename} idéntico, no se copia")
        else:
            # Si no existe, simplemente copiarlo
            shutil.copy2(source_path, target_path)
            print(f"📝 Archivo {filename} copiado")
            count += 1
    
    return count

def files_are_identical(file1, file2):
    """Compara dos archivos para ver si son idénticos"""
    # Para archivos pequeños, comparación directa
    if os.path.getsize(file1) != os.path.getsize(file2):
        return False
    
    with open(file1, 'rb') as f1, open(file2, 'rb') as f2:
        # Leer y comparar en bloques para archivos grandes
        chunk_size = 8192
        while True:
            chunk1 = f1.read(chunk_size)
            chunk2 = f2.read(chunk_size)
            if chunk1 != chunk2:
                return False
            if not chunk1:  # EOF
                return True

def main():
    """Función principal para migrar imágenes"""
    print("🚀 Iniciando migración de imágenes a directorios compartidos...")
    
    # Asegurar que los directorios compartidos existan
    ensure_directories()
    
    # Rutas de origen para NURR-GO
    nurr_go_profile = os.path.join("NURR-GO", "backend", "static", "perfil")
    nurr_go_cover = os.path.join("NURR-GO", "backend", "static", "portada")
    nurr_go_publications = os.path.join("NURR-GO", "backend", "static", "publicaciones")
    
    # Rutas de origen para socialnurr
    socialnurr_profile = os.path.join("socialnurr", "static", "perfil")
    socialnurr_cover = os.path.join("socialnurr", "static", "portada")
    socialnurr_publications = os.path.join("socialnurr", "static", "publicaciones")
    
    # Migrar imágenes de perfil
    print("\n📷 Migrando imágenes de perfil...")
    count_nurr_go = migrate_images_from_app("nurr_go", nurr_go_profile, SHARED_PROFILE_IMAGES)
    count_socialnurr = migrate_images_from_app("socialnurr", socialnurr_profile, SHARED_PROFILE_IMAGES)
    print(f"✅ Migración de imágenes de perfil completada: {count_nurr_go + count_socialnurr} archivos migrados")
    
    # Migrar imágenes de portada
    print("\n🖼️ Migrando imágenes de portada...")
    count_nurr_go = migrate_images_from_app("nurr_go", nurr_go_cover, SHARED_COVER_IMAGES)
    count_socialnurr = migrate_images_from_app("socialnurr", socialnurr_cover, SHARED_COVER_IMAGES)
    print(f"✅ Migración de imágenes de portada completada: {count_nurr_go + count_socialnurr} archivos migrados")
    
    # Migrar imágenes de publicaciones
    print("\n📰 Migrando imágenes de publicaciones...")
    count_nurr_go = migrate_images_from_app("nurr_go", nurr_go_publications, SHARED_PUBLICATION_IMAGES)
    count_socialnurr = migrate_images_from_app("socialnurr", socialnurr_publications, SHARED_PUBLICATION_IMAGES)
    print(f"✅ Migración de imágenes de publicaciones completada: {count_nurr_go + count_socialnurr} archivos migrados")
    
    print("\n🎉 Migración completada exitosamente!")
    print("Las imágenes ahora están disponibles en los directorios compartidos.")

if __name__ == "__main__":
    main()