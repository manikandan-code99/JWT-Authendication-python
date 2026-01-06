from rest_framework.views import APIView
from rest_framework.response import Response
from .models import UserCreate
from .serializers import CustomTokenserializer

class UserCreateView(APIView):

    def post(self,request):
        newuser=UserCreate(username=request.data['username'],email=request.data['email'])
        
        newuser.set_password(request.data['password'])
        newuser.save()
        return Response('new one addedddddd.....')
    

class UserLoginView(APIView):
    def post(self,request):
        userdata=CustomTokenserializer(data=request.data)
        if userdata.is_valid():
            return Response(userdata.validated_data)
        else:
            return Response(userdata.errors)
    
