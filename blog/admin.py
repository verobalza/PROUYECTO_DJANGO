#Creamos un admin para que el cliente pueda agregar publicaciones sin tocar el codigo 
#usuario veronica | contraseña: 1234Abc.

from django.contrib import admin 
from . models import Publicacion # importamos el modelo publicacion


admin.site.register(Publicacion)

# Register your models here.
