from django.shortcuts import render, redirect
from django.contrib import messages
from .dao import NotificationDAO


def notification_list(request):
    customer_id = request.session.get('customer_id')
    if not customer_id:
        return redirect('login')
    notifications = NotificationDAO.get_by_customer(customer_id)
    return render(request, 'notification/notifications.html', {'notifications': notifications})


def mark_read(request, notif_id):
    NotificationDAO.mark_as_read(notif_id)
    return redirect('notification_list')


def mark_all_read(request):
    customer_id = request.session.get('customer_id')
    if customer_id:
        NotificationDAO.mark_all_read(customer_id)
    return redirect('notification_list')
