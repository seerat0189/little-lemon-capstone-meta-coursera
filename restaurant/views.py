from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from .models import Menu, Booking
import json
from datetime import date

def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

def book(request):
    today = date.today()
    return render(request, 'book.html', {"today": today})

def menu(request):
    menu_data = Menu.objects.all().order_by('name')
    return render(request, 'menu.html', {'menu': menu_data})

def menu_item(request, pk):
    item = get_object_or_404(Menu, pk=pk)
    return render(request, 'menu_item.html', {'item': item})


from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def bookings(request):

    if request.method == 'GET':

        date_param = request.GET.get('date')

        if date_param:
            bookings = Booking.objects.filter(reservation_date=date_param)
        else:
            bookings = Booking.objects.all()

        data = list(bookings.values())

        return JsonResponse(data, safe=False)


    if request.method == 'POST':

        data = json.loads(request.body)

        first_name = data['first_name']
        reservation_date = data['reservation_date']
        reservation_slot = data['reservation_slot']

        # check duplicate booking
        if Booking.objects.filter(
            reservation_date=reservation_date,
            reservation_slot=reservation_slot
        ).exists():

            return JsonResponse({"error": "Slot already booked"}, status=400)

        Booking.objects.create(
            first_name=first_name,
            reservation_date=reservation_date,
            reservation_slot=reservation_slot
        )

        return JsonResponse({"success": True})

def reservations(request):
    bookings = Booking.objects.all().values()
    return JsonResponse(list(bookings), safe=False)