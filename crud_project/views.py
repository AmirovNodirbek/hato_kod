from rest_framework import viewsets
from .models import Contact
from .serializers import ContactSerializer
from rest_framework.generics import (
    ListAPIView,
    CreateAPIView,
    UpdateAPIView,
    DestroyAPIView,
    RetrieveAPIView
)

class ContactViewSet(viewsets.ModelViewSet):
    queryset = Contact.objects.all()
    serializer_class = ContactSerializer

class ContactListApiView(ListAPIView):
    queryset = Contact.objects.all()
    serializer_class = ContactSerializer

class ContactCreateApiView(CreateAPIView):
    queryset = Contact.objects.all()
    serializer_class = ContactSerializer

class ContactUpdateApiView(UpdateAPIView):
    queryset = Contact.objects.all()
    serializer_class = ContactSerializer

class ContactDeleteApiView(DestroyAPIView):
    queryset = Contact.objects.all()
    serializer_class = ContactSerializer

class ContactRetrieveApiView(RetrieveAPIView):
    queryset = Contact.objects.all()
    serializer_class = ContactSerializer