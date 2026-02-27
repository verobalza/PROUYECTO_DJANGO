from django.db import models #importamos models para trabajar con él


# hacemos nuestro modelo de datos, definiendo nuestras columnas lo que ocuparan y como se guardarán
class Publicacion(models.Model): 

    titulo= models.CharField(max_length=200)
    contenido = models.TextField() #guarda mucha cantidad de texto
    fecha_publicacion = models.DateTimeField(auto_now_add=True) #guarda automaticamente la hora en la que se crea en esta caso la publicacion

    #Creamos una clase meta para decirle como deben de comportarse 
    class Meta:
        ordering = ['-fecha_publicacion'] #ordena del mas reciente al mas antiguo

    def __str__(self):
        return self.titulo 