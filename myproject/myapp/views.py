from django.shortcuts import get_object_or_404, render, HttpResponse, redirect
from . models import Member
from . forms import MemberForm

def home(request):
    all_Members= Member.objects.all()
    if request.method == "POST":
        form = MemberForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = MemberForm()
    #return HttpResponse("Hello World! This is my Homepage")
    return render(request, 'home.html',{'form': form, 'all':all_Members})
def about(request):
    #return HttpResponse("This is about page")
    return render(request, 'about.html')
def contact(request):
    #return HttpResponse("This is contact page")
    return render(request, 'contact.html')
def delete_member(request, id):
    member = get_object_or_404(Member, id=id)
    member.delete()
    return redirect('home')
def update_member(request, id):
    member = get_object_or_404(Member, id=id)
    if request.method == "POST":
        form = MemberForm(request.POST, instance=member)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = MemberForm(instance=member)
    return render(request, 'update.html', {'form': form}) 