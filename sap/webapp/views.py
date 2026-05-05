from django.http import HttpResponse
from django.shortcuts import render

from personas.models import Persona


# Create your views here.
def Bienvenido(request):
    # context={'msg1':'valor mensaje 1',
    #          'msg2': 'valor mensaje 2',
    #          'nombre':'Dayana '}
    # #return render(request,'bienvenido.html',context)
    # #return render(request,'bienvenido.html',{'msg1':'valor mensaje 1','msg2': 'valor mensaje 2','nombre':'Dayana '})

     no_personas=Persona.objects.count()
     chao =Persona.objects.all()
     return render(request,'bienvenido.html',{'no_personas':no_personas ,'personas':chao})