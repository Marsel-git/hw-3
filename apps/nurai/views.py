from django.shortcuts import render

# Create your views here.

def index(request):
    return render(request, 'index.html')

def blog(request):
    return render(request, 'blog.html')

def blog_single(request):
    return render(request, 'blog-single.html')

def portfolio_single(request):
    return render(request, 'portfolio-single.html')

def service_single(request):
    return render(request, 'service-single.html')
