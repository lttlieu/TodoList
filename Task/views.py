from django.shortcuts import render

def dashboard(request):
    return render(request, 'Task/tong-quan.html')
