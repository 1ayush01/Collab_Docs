
from django.contrib import admin
from django.urls import path
from documents import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.document_list,name='document_list'),
    path('register/', views.register, name ='register'),
    path('login/', views.login_view,name='login'),
    path('logout/',views.logout_view,name='logout'),
    path('documents/<int:doc_id>/', views.document_editor ,name='document_editor'),

]
