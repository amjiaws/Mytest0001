
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Employee
from .serializers import Employee_Serializer
from django.db.models import Q

class List_Employee(APIView):

    def get(self, request):
        employees = Employee.objects.all()
        serializer = Employee_Serializer(employees, many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)

class Add_Employee(APIView):
    def post(self, request):
        serializer = Employee_Serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED
            )
        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

class Edit_Employee(APIView):
    def put(self,request,pk):
        s=Employee.objects.get(id=pk)
        serializer = Employee_Serializer(s,data=request.data,partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED
                            )
        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

class Delete_Employee(APIView):
    def delete(self,request,pk):
        try:
            s = Employee.objects.get(id=pk)
        except:
            return Response("No data Found ",status=status.HTTP_400_BAD_REQUEST)
        else:
            s.delete()
            return Response("deleted", status=status.HTTP_200_OK)


class Retrieve_Employee(APIView):
    def get(self,request,pk):
        try:
            s = Employee.objects.get(id=pk)
        except:
            return Response("No data Found ", status=status.HTTP_400_BAD_REQUEST)
        else:
            e=Employee_Serializer(s)
            return Response(e.data, status=status.HTTP_200_OK)



class SearchAPIView(APIView):
    def get(self,request):
        query = self.request.query_params.get("search")
        if query:
            b=Employee.objects.filter(Q(name__icontains=query)|Q(age__icontains=query)|Q(address__icontains=query)|Q(designation__icontains=query)
            |Q(salary__icontains=query))
            if not b.exists():
                return Response({'msg':'Employee not found'},status=status.HTTP_404_NOT_FOUND)
            else:
                emp = Employee_Serializer(b, many=True)
                return Response(emp.data,status=status.HTTP_200_OK)
