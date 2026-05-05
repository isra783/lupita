import re

from django.forms import  modelform_factory
from django.shortcuts import render, redirect

from personas.models import Persona


# Create your views here.

def detallepersona(request,id):
    persona=Persona.objects.get(pk=id)
    return render(request,'personas/detalle.html',{'persona':persona})

personaForm = modelform_factory(Persona,exclude=[])

def nuevaPersona(request):
    if request.method == "POST":
        form_p= personaForm(request.POST)
        if form_p.is_valid():
            form_p.save()
            return redirect('home')
        else:
            return render(request,'personas/nuevo.html',{'form_p':form_p})

    form_p = personaForm() # crea un formulario vacio
    return render(request,'personas/nuevo.html',{'form_p':form_p})
