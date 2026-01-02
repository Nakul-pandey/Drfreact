from django.shortcuts import render,redirect
from rest_framework.decorators import api_view,permission_classes
from rest_framework.response import Response
from django.db.models import Q
from rest_framework.views import APIView
from rest_framework.exceptions import NotFound
from rest_framework.permissions import IsAuthenticated
# from django.http import JsonResponse

from .models import *
from .serializers import AdvocateSerializer,CompanySerializer


# Create your views here.
@api_view(['GET'])
def index(request):
 data=['advocates/','advocates/username']
 return Response(data)

@api_view(['GET', 'POST'])
# @permission_classes([IsAuthenticated])
def advocate_list(request):
 if request.method == "GET":
  
   query= request.GET.get('query')
   if query == None:
        query=""

 
   advocates= Advocate.objects.filter(Q(username__icontains = query) | Q(bio__icontains=query)) 
   serializer= AdvocateSerializer(advocates , many=True)
   return Response(serializer.data)
    
 if request.method == "POST":
    advocate = Advocate.objects.create(
     username= request.data['username'],
     bio= request.data['bio']
   )
    serializer=AdvocateSerializer(advocate, many=False)
    return Response(serializer.data)


class AdvocateDetail(APIView):
  
    def get_object(self, username):
        try:
            return Advocate.objects.get(username__iexact=username)
        except Advocate.DoesNotExist:
            raise NotFound(detail="Advocate does not exist")
            


    def get(self, request, username):
       advocate = self.get_object(username)
       serializer= AdvocateSerializer(advocate, many=False)
       return Response(serializer.data)
       
    def put(self,request,username):
       advocate = self.get_object(username)
       advocate.username = request.data['username']
       advocate.bio = request.data['bio']
       advocate.save()
   
       serializer= AdvocateSerializer(advocate, many=False)
       return Response(serializer.data)
    
    def delete(self,request,username):
        advocate = self.get_object(username)

        advocate.delete()
        return Response("user is deleted")
       



# @api_view(['GET','PUT','DELETE'])
# def advocate_detail(request, username ):
#  advocate = Advocate.objects.get(   username__iexact=username  )
#  if request.method == 'GET':
#    serializer= AdvocateSerializer(advocate, many=False)
#    return Response(serializer.data)
 
 
#  if request.method == 'PUT':
#    advocate.username = request.data['username']
#    advocate.bio = request.data['bio']
#    advocate.save()

#    serializer= AdvocateSerializer(advocate, many=False)
#    return Response(serializer.data)   
 
 
#  if request.method == 'DELETE': 
#    advocate.delete()
#    return Response("user is deleted")
   

@api_view(['GET'])
def companies_list(request):
   company = Company.objects.all()
   serializer = CompanySerializer(company, many=True)
   return Response(serializer.data)
