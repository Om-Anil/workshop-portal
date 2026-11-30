from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView
from .forms import ProfileUpdateForm, UserRegisterForm, WorkshopForm
from .models import Profile, Workshop


class SignupView(CreateView):
    form_class = UserRegisterForm
    template_name = "signup.html"
    success_url = reverse_lazy("login")
    def form_valid(self, form):
        messages.success(self.request, "Your account was created. Please log in.")
        return super().form_valid(form)


class PortalLoginView(LoginView):
    template_name = "login.html"
    redirect_authenticated_user = True
    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        for field in form.fields.values():
            field.widget.attrs["class"] = "form-control"
        return form
    def form_invalid(self, form):
        messages.error(self.request, "Login failed. Check your username and password.")
        return super().form_invalid(form)


class PortalLogoutView(LogoutView):
    def post(self, request, *args, **kwargs):
        messages.success(request, "You have been logged out.")
        return super().post(request, *args, **kwargs)


class WorkshopListView(ListView):
    model = Workshop
    template_name = "workshop_list.html"
    context_object_name = "workshops"
    paginate_by = 5


class WorkshopDetailView(DetailView):
    model = Workshop
    template_name = "workshop_detail.html"


class WorkshopCreateView(LoginRequiredMixin, CreateView):
    model = Workshop
    form_class = WorkshopForm
    template_name = "workshop_form.html"
    success_url = reverse_lazy("workshop-list")
    def form_valid(self, form):
        messages.success(self.request, "Workshop created successfully.")
        return super().form_valid(form)


class WorkshopUpdateView(LoginRequiredMixin, UpdateView):
    model = Workshop
    form_class = WorkshopForm
    template_name = "workshop_form.html"
    success_url = reverse_lazy("workshop-list")
    def form_valid(self, form):
        messages.success(self.request, "Workshop updated successfully.")
        return super().form_valid(form)


class WorkshopDeleteView(LoginRequiredMixin, DeleteView):
    model = Workshop
    template_name = "workshop_delete.html"
    success_url = reverse_lazy("workshop-list")
    def form_valid(self, form):
        messages.success(self.request, "Workshop deleted successfully.")
        return super().form_valid(form)


class ProfileView(LoginRequiredMixin, View):
    template_name = "profile.html"
    def get(self, request):
        profile, _ = Profile.objects.get_or_create(user=request.user)
        return self.render(request, ProfileUpdateForm(instance=profile))
    def post(self, request):
        profile, _ = Profile.objects.get_or_create(user=request.user)
        form = ProfileUpdateForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile picture updated.")
            return redirect("profile")
        return self.render(request, form)
    def render(self, request, form):
        from django.shortcuts import render
        return render(request, self.template_name, {"form": form})
