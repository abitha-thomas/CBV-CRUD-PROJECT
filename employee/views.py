from django.shortcuts import render
from rest_framework.views import APIView
from .models import Employee
from .serializer import EmployeeSerializer
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

class EmployeeApiView(APIView):

#GET - List all employees/get single employee
    def get(self,request , pk=None):
        if pk is not None :
            employee = get_object_or_404(Employee , id = pk)
            serializer = EmployeeSerializer(employee)
            return Response(serializer.data , status=status.HTTP_200_OK)
        employee = Employee.objects.all()
        serializer = EmployeeSerializer(employee ,many=True)
        return Response(serializer.data , status=status.HTTP_200_OK)
    

#POST create Employee
    def post(self ,request, fromat=None):
        serializer = EmployeeSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'message' :'employee created successfully'},status=status.HTTP_201_CREATED)
        return Response(serializer.errors ,status=status.HTTP_400_BAD_REQUEST)
    

# PUT -Full update employee
    def put(self,request,pk):
        employee = get_object_or_404(Employee , id = pk)
        seralizer = EmployeeSerializer(employee ,data = request.data)
        if seralizer.is_valid():
            seralizer.save()
            return Response({'message' :'employee updated successfully'},status=status.HTTP_400_BAD_REQUEST)
        return Response(seralizer.errors , status=status.HTTP_400_BAD_REQUEST)


# PATCH - Partial update employee
    def patch(self, request, pk):
        employee = get_object_or_404(Employee, id=pk)
        serializer = EmployeeSerializer( employee,data=request.data, partial=True )
        if serializer.is_valid():
            serializer.save()
            return Response({'message': 'Employee updated successfully'}, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

# DELETE - Delete employee
    def delete(self, request, pk):
        employee = get_object_or_404(Employee, id=pk)
        employee.delete()
        return Response({'message': 'Employee deleted successfully'},status=status.HTTP_200_OK )

    

    

      

    
        

