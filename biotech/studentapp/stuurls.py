from django.urls import path
from . import views

urlpatterns = [
    path('',views.stuparent,name='stuparent') ,
    path('stuhome/',views.stuhome,name='stuhome') ,
    path('stunews/',views.stunews,name='stunews') ,
    #path('viewnews/',views.viewnews,name='viewnews') ,#
    path('stustudy',views.stustudy,name='stustudy') ,
    path('stufeedback',views.stufeedback,name='stufeedback') ,
    path('stuviewfeedback',views.viewfeedback,name='viewfeedback') ,
]