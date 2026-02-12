from django.urls import path
from mysite import views

urlpatterns = [
  path('',views.home,name='home'),
  path('insert',views.insertData,name="insertData"),
  path('update/<id>',views.updateData,name="updateData"),
  path('delete/<id>',views.deleteData,name="deleteData"),
]
