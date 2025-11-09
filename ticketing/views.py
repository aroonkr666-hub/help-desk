from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from .models import Ticket
from django.contrib import messages

def create_ticket(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        priority = request.POST.get('priority')

        # Simple auto-assignment: Assign to the first superuser/admin available
        admin_user = User.objects.filter(is_superuser=True).first()

        Ticket.objects.create(
            title=title,
            description=description,
            priority=priority,
            created_by=request.user,  # Assumes user is logged in
            assigned_to=admin_user
        )
        
        # In a real app, an email would be sent here. We'll just show a message.
        messages.success(request, 'Ticket created successfully and assigned!')
        return redirect('create_ticket')

    return render(request, 'ticketing/create_ticket.html')