from django.shortcuts import render,HttpResponse

# Create your views here.
def homePage(request):
    context = {
        'name':'Ramya',
        'stud_id':1001,
        'email_id':'abc@email.com'
    }
    return render(request, 'index.html', context)

def aboutus(request):
    return render(request, 'about.html')

def service(request):
    return render(request, 'service.html')

def contactus(request):
    return render(request, 'contact.html') 

#write logic for add of two num

def SimpleIntrest(request):
    if request.method == 'POST':
        var1 = int(request.POST['fvalue1'])
        var2 = int(request.POST['fvalue2'])
        var3 = int(request.POST['fvalue2'])
        result = (var1 * var2 * var3) // 100
    return render(request, 'result.html', {'SimpleIntrest': result})


