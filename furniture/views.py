from django.contrib.auth.views import LoginView
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView

from .models import Furniture
from .forms import SignUpForm


class FurnitureListView(ListView):
    model = Furniture
    template_name = "furniture/home.html"
    context_object_name = "furnitures"
    paginate_by = 6

    def get_queryset(self):
        queryset = Furniture.objects.all().order_by("-id")

        search = self.request.GET.get("q")

        if search:
            queryset = queryset.filter(
                name__icontains=search
            )

        return queryset


class FurnitureDetailView(DetailView):
    model = Furniture
    template_name = "furniture/detail.html"
    context_object_name = "furniture"


class SignUpView(CreateView):
    form_class = SignUpForm
    template_name = "registration/signup.html"
    success_url = reverse_lazy("login")


class UserLoginView(LoginView):
    template_name = "registration/login.html"