from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

class CustomTokenserializer(TokenObtainPairSerializer):
    def validate(self,attras):
        data=super().validate(attras)

        data.update({
            "username":self.user.username
        })
        return data