
from django.urls import path
from . views import ProductApiView

urlpatterns = [
    path('products/', ProductApiView.as_view()),
    path('products/<int:pk>/', ProductApiView.as_view()),

]
