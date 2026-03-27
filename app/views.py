from django.shortcuts import render
from app.models import *
# Create your views here.
def display_Country(request):

    QLCNO=Country.objects.all()

    #QLCNO=Country.objects.filter(Country_name__startswith='i')
    #QLCNO=Country.objects.filter(Country_name__endswith='a')
    #QLCNO=Country.objects.filter(Country_currency__startswith='r')
    QLCNO=Country.objects.filter(Country_currency__endswith='n')

    d={'QLCNO':QLCNO}
    return render(request,'display_Country.html',d)




def display_Capital(request):
    QLCPO=Capital.objects.all()

    #QLCPO=Capital.objects.filter(capital_id=1000)
    #QLCPO=Capital.objects.filter(capital_id__range=(1000,3000))
    #QLCPO=Capital.objects.filter(capital_name__startswith='d')
    #QLCPO=Capital.objects.filter(capital_name__endswith='n')
    #QLCPO=Capital.objects.filter(capital_name__regex='^W\w+)
    
    d={'QLCPO':QLCPO}
    return render(request,'display_Capital.html',d)











 
