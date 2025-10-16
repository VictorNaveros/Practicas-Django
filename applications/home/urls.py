from django.urls import path
from . import views 

urlpatterns=[
    path('home/', views.IndexView.as_view()),
    path('lista/', views.PruebaListaView.as_view()),
    path('pruebamodels/', views.PruebaModelListView.as_view()),
] 