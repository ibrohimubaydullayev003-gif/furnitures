from django.urls import path
from .views import (
    FurnitureListView,
    FurnitureDetailView,
    SignUpView,
    UserLoginView
)

urlpatterns = [
    path("", FurnitureListView.as_view(), name="home"),
    path("detail/<int:pk>/",
         FurnitureDetailView.as_view(),
         name="detail"),

    path("signup/",
         SignUpView.as_view(),
         name="signup"),

    path("login/",
         UserLoginView.as_view(),
         name="login"),
]