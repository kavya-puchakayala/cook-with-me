from django.shortcuts import render,redirect
from reciepe.models import ReciepeData

# Create your views here.
def home(request):
    if request.method=='POST':
        reciepe_name=request.POST.get('reciepe_name','')
        reciepe_desc=request.POST.get('Reciepe_desc','')
        rating=request.POST.get('rating','')
        image=request.FILES.get('reciepe_img','')
        ReciepeData.objects.create(reciepe_name=reciepe_name,reciepe_description=reciepe_desc,reciepe_rating=rating,image=image)
        return redirect('home')


        # return render(request,'home.html',context={'reciepe_name':reciepe_name,'reciepe_desc':reciepe_desc,'rating':rating,'image':image})

    return render(request,'home.html')


def view_rec(request):
    reciepe_datas=ReciepeData.objects.all()
    return render(request,'view_rec.html',{'datas':reciepe_datas})

def view_one(request,id):
    data=ReciepeData.objects.get(reciepe_id=id)
    return render(request,'view_one.html',{'data':data})


def update_rec(request,rec_id):
    if request.method=="POST":
        rec=ReciepeData.objects.get(reciepe_id=rec_id)
        rec.reciepe_name=request.POST.get('reciepe_name','')
        rec.reciepe_description=request.POST.get('reciepe_description','')
        rec.reciepe_rating=request.POST.get('rating','')

        if request.FILES.get('image',''):
            rec.image=request.POST.get('image','')
        rec.save()

        return redirect('view_rec')
       
    data=ReciepeData.objects.get(reciepe_id=rec_id)
    return render(request,'update_rec.html',{'data':data})

def delete_rec(request,rec_id):
    rec = ReciepeData.objects.get(reciepe_id=rec_id)
    rec.delete()
    return redirect('view_rec')
