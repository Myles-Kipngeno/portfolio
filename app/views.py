from django.http import HttpResponse

def home(request):
    return HttpResponse("Welcome to home page!")
def about(request):
    return HttpResponse("Welcome to the about page!")
def services(request):
    return HttpResponse("Welcome to the services page!")