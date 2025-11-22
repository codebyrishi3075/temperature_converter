from django.http import JsonResponse
from django.shortcuts import render

def index(request):
    return render(request, 'converter.html')

def convert_temp(request):
    if request.method == 'POST':
        try:
            celsius = float(request.POST.get('num'))
            fahrenheit = (celsius * 9/5) + 32
            return JsonResponse({'result': round(fahrenheit, 2), 'num': celsius})
        except (ValueError, TypeError):
            return JsonResponse({'error': 'Invalid input.'}, status=400)
    return render(request, 'converter.html')
