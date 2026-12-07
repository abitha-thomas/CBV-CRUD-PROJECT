from django.db import models

class Employee(models.Model):
    emp_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    def __str__(self):
        return self.emp_name