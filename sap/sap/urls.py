"""
URL configuration for sap project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from webapp.views import Bienvenido

from personas.views import detallepersona

from personas.views import nuevaPersona

from personas.views import eliminarpersona,editarpersona

from personas.views import export_to_excel

from personas.views import buscarpersona

urlpatterns = [
    path('admin/', admin.site.urls),
    path('veneno/',Bienvenido,name='home'),
    path('detalle_x/<int:id>/',detallepersona),
    path('veneno/nuevapersona/',nuevaPersona),
    path('eliminar/<int:id>/',eliminarpersona),
    path('editar/<int:id>/',editarpersona),
    path('exportar/',export_to_excel,name='exportar excel'),
    path("buscar/",buscarpersona, name="buscarpersona")


]
