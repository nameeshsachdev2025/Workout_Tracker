from django.urls import path,include
from home.views import RegisterAPI,ProtectedView,LogsView,LogsDetailView,weekly_summary,top_workouts

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)



urlpatterns = [
    path('register/',RegisterAPI.as_view()),
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),#refreshing token whenever it expires
    path('protected/',ProtectedView.as_view()),
    path('logs/',LogsView.as_view()),
    path('logs/<int:log_id>/',LogsDetailView.as_view()),
    path('summary/weekly/',weekly_summary),
    path('summary/top-workouts/',top_workouts),

]
