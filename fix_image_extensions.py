import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'migration.settings')
django.setup()

from core.models import TourImage

print("🔧 Corrigiendo extensiones de imágenes de .jpg a .jpeg...")

# Obtener todas las imágenes
tour_images = TourImage.objects.all()
print(f"📸 Imágenes encontradas: {tour_images.count()}")

updated_count = 0
for img in tour_images:
    if img.image_url.endswith('.jpg'):
        old_url = img.image_url
        # Cambiar .jpg por .jpeg
        img.image_url = img.image_url.replace('.jpg', '.jpeg')
        img.save()
        print(f"   ✅ {old_url} → {img.image_url}")
        updated_count += 1

print(f"\n🎉 Corrección completada!")
print(f"📊 {updated_count} imágenes actualizadas a extensión .jpeg")

# Verificación final
print("\n🔍 VERIFICACIÓN FINAL:")
tour_images = TourImage.objects.all().order_by('tour_id')
for img in tour_images:
    print(f"   Tour ID {img.tour_id}: {img.image_url}")