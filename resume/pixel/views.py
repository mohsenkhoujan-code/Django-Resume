from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404
from pixel.datas import apearance_data as ad
# Create your views here.
def house(req):
    return render(req,'index.html',ad)

def resume(req):
    return render(req,'pages/resume.html',ad)

def skills(req):
    return render(req,'pages/skills.html',ad)

def projects(req):
    return render(req,'pages/projects.html',ad)

def contact(req):
    return render(req,'pages/contact.html',ad)


def testdb(req):
    from .models import Accounts
    acc = Accounts.objects.all()
    dic = {'accounts':acc}
    return render(req,'testdb.html',dic)

def blog(req):
    return render(req,'pages/blog.html')
def sin(req,number,number2,number3,acc):
    import math
    from .models import Accounts
    element = Accounts.objects.filter(id=acc)
    get_object_or_404(element)
    context = {'answer':math.sin(number),'answer2':math.cos(number2),'answer3':math.tan(number3)
               ,'obj':element[0]}
    return render(req,'testUD.htm',context)


