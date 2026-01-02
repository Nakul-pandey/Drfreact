from django.urls import path
from . import views

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)


urlpatterns = [
    path('', views.index   ),
    
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    
    path('advocates/', views.advocate_list  ),
    path('advocates/<str:username>/', views.AdvocateDetail.as_view()  ),
    path('companies/', views.companies_list  ),

    ] 