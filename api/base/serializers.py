from rest_framework.serializers import ModelSerializer, SerializerMethodField
from rest_framework import serializers
from .models  import Advocate ,Company

# employee_count = SerializerMethodField(read_only = True)


class CompanySerializer(ModelSerializer):
    
    class Meta:
        model= Company
        fields = '__all__'


        # def get_employee_count(self,obj):
        #     count = obj.advocates_set.count()
        #     return count


class AdvocateSerializer(ModelSerializer):
    company_name = serializers.CharField(
        source='company.name',
        read_only=True
    )
    employee_count = serializers.IntegerField(
        source='company.advocate_set.count',
        read_only=True
    )

    class Meta:
        model= Advocate
        fields = ['username', 'bio', 'company_name','employee_count']


