from django.shortcuts import render,redirect
from .models import Teacher
from django.contrib import messages

def home(request):
  obj = Teacher.objects.all()
  print(obj)
  context = {'obj':obj}
  return render(request,'home.html',context)

def insertData(request):
  if request.method == 'POST':
    name = request.POST.get('name')
    email_id  = request.POST.get('email_id')
    city = request.POST.get('city'),
    contact_no = request.POST.get('contact_no')
    print(name, email_id, city, contact_no)

    query = Teacher(
      name = name,
      email_id = email_id,
      city = city,
      contact_no = contact_no
    )

    query.save()
    messages.info(request,"Data inserted Successfully")
    return redirect('/')

  return render(request,'home.html')

def updateData(request,id):
  if request.method == 'POST':
    name = request.POST['name']
    email_id = request.POST['email_id']
    city = request.POST['city']
    contact_no = request.POST['contact_no']

    edit = Teacher.objects.get(id = id)
    edit.name = name
    edit.email_id = email_id
    edit.city = city
    edit.contact_no = contact_no
    edit.save()
    messages.warning(request,"Data Updated Successfully")
    return redirect("/")
  
  d = Teacher.objects.get(id=id)
  context = {'d':d}
  return render(request,"edit.html",context)

def deleteData(request,id):
  d = Teacher.objects.get(id = id)
  d.delete()
  messages.error(request,"Data Deleted Successfully")





  
