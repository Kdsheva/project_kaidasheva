from django.shortcuts import render
from django.views.generic import TemplateView
from .models import Post

class HomePageView(TemplateView):
    template_name = "home.html"

class AboutPageView(TemplateView):
    template_name = "about.html"