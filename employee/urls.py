from django.urls import path
from .views import EmployeeApiView

urlpatterns = [
    path('employees/', EmployeeApiView.as_view()),
    path('employees/<int:pk>/', EmployeeApiView.as_view()),
]