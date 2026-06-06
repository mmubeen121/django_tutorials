from django.shortcuts import render, get_object_or_404
from .models import Contact

# Create your views here.


def contact_list(request):
    get_contacts = Contact.objects.all()
    return render(request, 'contact_list.html', {'contacts': get_contacts})


def contact_detail(request, name):
    contact = get_object_or_404(Contact, name=name)
    return render(request, 'contact_detail.html', {'contact': contact})
