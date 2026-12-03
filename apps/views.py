from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView, FormView,TemplateView

from .forms import UserModelForm, LoginForm, ContactModelForm

# Create your views here.


class RegisterCreatView(CreateView):
    template_name = 'register.html'
    form_class = UserModelForm
    success_url =reverse_lazy('login')
    # def form_invalid(self, form):
    #     mssg=form.errors.values()
    #     for m in mssg:
    #         messages.error(self.request, m)
    #     return super().form_invalid(form)


    def form_invalid(self, form):
        print("FORM ERRORS:", form.errors)
        print("CLEANED DATA:", form.cleaned_data)
        return super().form_invalid(form)


class LoginFormView(FormView):
    template_name = 'login.html'
    form_class = LoginForm
    success_url = reverse_lazy('dashboard')

    def form_valid(self, form):
        login(self.request, form.user)
        return super().form_valid(form)

    def form_invalid(self, form):
        for m in form.errors.values():
            messages.error(self.request, m)
        return super().form_invalid(form)


class DashboardView(LoginRequiredMixin,TemplateView):
    login_url = 'login'
    template_name = 'contacts.html'

    def get_context_data(self, **kwargs):
        data=super().get_context_data(**kwargs)
        data['active'] = "dashboard"
        return data


from django.views.generic import (
    ListView, CreateView, UpdateView, DeleteView
)
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Contact
from .forms import ContactModelForm


class ContactListView(LoginRequiredMixin, ListView):
    model = Contact
    template_name = 'contacts.html'
    context_object_name = 'contacts'

    def get_queryset(self):
        query = self.request.GET.get('q')

        contacts = Contact.objects.filter(owner=self.request.user)

        if query:
            contacts = contacts.filter(full_name__icontains=query)

        return contacts


class ContactCreateView(LoginRequiredMixin, CreateView):
    model = Contact
    form_class = ContactModelForm
    template_name = 'contact_add.html'
    success_url = reverse_lazy('contacts')

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)


class ContactUpdateView(LoginRequiredMixin, UpdateView):
    model = Contact
    form_class = ContactModelForm
    template_name = 'contact_edit.html'
    success_url = reverse_lazy('contacts')

    def get_queryset(self):
        return Contact.objects.filter(owner=self.request.user)


class ContactDeleteView(LoginRequiredMixin, DeleteView):
    model = Contact
    template_name = 'contact_delete.html'
    success_url = reverse_lazy('contacts')

    def get_queryset(self):
        return Contact.objects.filter(owner=self.request.user)