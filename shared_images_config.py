import os

# Ruta base para las imágenes compartidas
SHARED_IMAGES_BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "shared_static")

# Rutas específicas para diferentes tipos de imágenes
SHARED_PROFILE_IMAGES = os.path.join(SHARED_IMAGES_BASE, "perfil")
SHARED_COVER_IMAGES = os.path.join(SHARED_IMAGES_BASE, "portada")
SHARED_PUBLICATION_IMAGES = os.path.join(SHARED_IMAGES_BASE, "publicaciones")

# Rutas para acceso web (URLs)
STATIC_PROFILE_URL = "/shared_images/perfil"
STATIC_COVER_URL = "/shared_images/portada"
STATIC_PUBLICATION_URL = "/shared_images/publicaciones"
# Ruta adicional para otros tipos de imágenes
STATIC_OTHER_URL = "/shared_images/otros"

# Función para obtener la ruta física de una imagen de perfil
def get_profile_image_path(filename):
    return os.path.join(SHARED_PROFILE_IMAGES, filename)

# Función para obtener la ruta física de una imagen de portada
def get_cover_image_path(filename):
    return os.path.join(SHARED_COVER_IMAGES, filename)

# Función para obtener la ruta física de una imagen de publicación
def get_publication_image_path(filename):
    return os.path.join(SHARED_PUBLICATION_IMAGES, filename)

# Función para obtener la URL de una imagen de perfil
def get_profile_image_url(filename):
    return f"{STATIC_PROFILE_URL}/{filename}"

# Función para obtener la URL de una imagen de portada
def get_cover_image_url(filename):
    return f"{STATIC_COVER_URL}/{filename}"

# Función para obtener la URL de una imagen de publicación
def get_publication_image_url(filename):
    return f"{STATIC_PUBLICATION_URL}/{filename}"

# Función para guardar una imagen de perfil
def save_profile_image(filename, file_content):
    # Asegurar que el directorio existe
    os.makedirs(SHARED_PROFILE_IMAGES, exist_ok=True)
    
    # Guardar el archivo
    file_path = get_profile_image_path(filename)
    with open(file_path, "wb") as f:
        f.write(file_content)
    
    return get_profile_image_url(filename)

# Función para guardar una imagen de portada
def save_cover_image(filename, file_content):
    # Asegurar que el directorio existe
    os.makedirs(SHARED_COVER_IMAGES, exist_ok=True)
    
    # Guardar el archivo
    file_path = get_cover_image_path(filename)
    with open(file_path, "wb") as f:
        f.write(file_content)
    
    return get_cover_image_url(filename)

# Función para guardar una imagen de publicación
def save_publication_image(filename, file_content):
    # Asegurar que el directorio existe
    os.makedirs(SHARED_PUBLICATION_IMAGES, exist_ok=True)
    
    # Guardar el archivo
    file_path = get_publication_image_path(filename)
    with open(file_path, "wb") as f:
        f.write(file_content)
    
    return get_publication_image_url(filename)

# Función para verificar si una imagen existe
def image_exists(image_path):
    return os.path.exists(image_path)

# Función para eliminar una imagen
def delete_image(image_path):
    if os.path.exists(image_path):
        os.remove(image_path)
        return True
    return False