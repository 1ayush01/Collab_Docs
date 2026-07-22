from django.shortcuts import render, redirect,get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login,logout,authenticate
from django.contrib.auth.models import User
from .models import Document 

def register(request):
    if request.user.is_authenticated:
        return redirect('document_list')
    if request.method =='POST':
        username= request.POST['username']
        password=request.POST['password']
        user = User.objects.create_user(username=username,password=password)
        login(request,user)
        return redirect('document_list')
    return render(request,'documents/register.html')

def login_view(request):
    if request.user.is_authenticated:
        return redirect('document_list')
    if request.method=='POST':
        username=request.POST['username']
        password=request.POST['password']
        user = authenticate(request,username=username,password=password)
        if user:
            login(request,user)
            return redirect('document_list')
    return render(request,'documents/login.html')

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def document_list(request):
    if request.method == 'POST':
        title = request.POST['title']
        doc = Document.objects.create(title=title, created_by=request.user)
        return redirect('document_editor', doc_id=doc.id)
    documents = Document.objects.all().order_by('-created_at')
    return render(request, 'documents/list.html', {'documents': documents})
   

@login_required
def document_editor(request,doc_id):
    document=get_object_or_404(Document,id = doc_id)
    return render(request,'documents/editor.html',{'document':document})
