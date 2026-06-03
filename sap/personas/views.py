import re

from django.forms import  modelform_factory
from django.http import HttpResponse
from django.shortcuts import render, redirect
from openpyxl.workbook import Workbook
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
    else:
        form_p=personaForm()# crea un formulario vacio
        return render(request, 'personas/nuevo.html', {'form_p': form_p})


def eliminarpersona(request,id):
    persona=Persona.objects.get(pk=id)
    if persona :
        persona.delete()
    return redirect('home')

def editarpersona(request,id):
    if request.method == "POST":
        persona = Persona.objects.get(pk=id)
        form_p = personaForm(request.POST, instance=persona)
        if form_p.is_valid():
            form_p.save()
            return redirect('home')
        else:
            return render(request, 'personas/nuevo.html', {'form_p': form_p})
    else:
        persona = Persona.objects.get(pk=id)
        form_p = personaForm(instance=persona)  # crea la instancia persona
        return render(request, 'personas/nuevo.html', {'form_p': form_p})

# FUNCION DE EXPORTACION DE EXEL
def export_to_excel(request):
    data = Persona.objects.all().values_list('id','nombre','apellido','email')
    print(data)
    data_actualizada = []

    for row_data in data:
        nombre_completo = f'{row_data[1]} {row_data[2]}'
        data_actualizada.append((row_data[0],nombre_completo,row_data[3]))

    #print(data_actualizada) #(2,July Alvarez, jalvar....),(3,Xavier Sanchez,xsanc...),(1,Xavier Sanchez, xsan...)
    workbook = Workbook()
    sheet = workbook.active

    #Cabecera de mi tabla
    headers = ['id','Nombres','Email']
    for colum_num, header in enumerate(headers,1):# 1 id, 2 nombre, 3 email
        #print(list(enumerate(headers,1))) #(1,id),(2,Nombres),(3,Email)
        sheet.cell(row=1,column=colum_num,value=header) # |id |   | Nombre |   | Email |

    #Cuerpo de la tabla
    for row_num,row_data in enumerate(data_actualizada,2):#(2,(2,July Alvarez,jalvar..)),(3,(3,Xavier....),(4,(1,Xavier Sanche...))
        print(list(enumerate(data_actualizada,2)))
        for col_num,cell_value in enumerate(row_data,1): #(1,2),(2,July Alvarez),(3,jalvar..)
            print(list(enumerate(row_data,1)))
            sheet.cell(row=row_num,column=col_num,value=cell_value)



    response = HttpResponse(content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
    response['Content/Disposition'] = 'attachment;filename=tabla.xlsx'
    workbook.save(response)
    return response

def buscarpersona(request):
    personas = Persona.objects.all()   # tabla principal
    resultados = None

    if request.method == "POST":
        apellido = request.POST.get("apellido")
        resultados = Persona.objects.filter(apellido__icontains=apellido)

    return render(request, "bienvenido.html", {
        "personas": personas,
        "resultados": resultados,
        "no_personas": personas.count()
    })


