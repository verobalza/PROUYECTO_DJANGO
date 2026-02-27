from django.shortcuts import render
from .models import Publicacion #importamos nuestro modelo

#hacemos nuestro metodo de lista de publicaciones 
def lista_publicaciones(request): #utilizamos requets para hacer la peticion

    publicaciones = Publicacion.objects.all() 
      #Obtiene todas las publicaciones que existan en la base de datos, ya vienen odenadas ya que lo hicimos en nuestro models

    return render(request, 'blog/listas.html', {'publicaciones':publicaciones}) # redirige a listas.html


