from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.views import LoginView, LogoutView
from django.db.models import Q
from django.shortcuts import redirect, render
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

from .forms import BookForm, ProfileUpdateForm, UserRegisterForm
from .models import Book, Profile


class HomeView(ListView):
    model = Book
    template_name = 'home.html'
    context_object_name = 'recent_books'

    def get_queryset(self):
        return Book.objects.select_related('owner').order_by('-created_at')[:5]

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_books'] = Book.objects.count()
        context['available_books'] = Book.objects.filter(availability_status=Book.Availability.AVAILABLE).count()
        context['reserved_books'] = Book.objects.filter(availability_status=Book.Availability.RESERVED).count()
        context['borrowed_books'] = Book.objects.filter(availability_status=Book.Availability.BORROWED).count()
        context['featured_book'] = Book.objects.filter(
            availability_status=Book.Availability.AVAILABLE
        ).select_related('owner').order_by('-created_at').first()
        return context


class SignupView(CreateView):
    form_class = UserRegisterForm
    template_name = 'signup.html'
    success_url = reverse_lazy('login')

    def form_valid(self, form):
        messages.success(self.request, 'Your account is ready. Please log in.')
        return super().form_valid(form)


class PortalLoginView(LoginView):
    template_name = 'login.html'
    redirect_authenticated_user = True

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        for field in form.fields.values():
            field.widget.attrs['class'] = 'form-control'
        return form

    def form_invalid(self, form):
        messages.error(self.request, 'Login failed. Check your username and password.')
        return super().form_invalid(form)


class PortalLogoutView(LogoutView):
    def post(self, request, *args, **kwargs):
        messages.success(request, 'You have been logged out.')
        return super().post(request, *args, **kwargs)


class ProfileView(LoginRequiredMixin, View):
    template_name = 'profile.html'

    def get(self, request):
        profile, _ = Profile.objects.get_or_create(user=request.user)
        return render(request, self.template_name, {'form': ProfileUpdateForm(instance=profile)})

    def post(self, request):
        profile, _ = Profile.objects.get_or_create(user=request.user)
        form = ProfileUpdateForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your profile picture has been updated.')
            return redirect('profile')
        return render(request, self.template_name, {'form': form})


class BookListView(ListView):
    model = Book
    template_name = 'book_list.html'
    context_object_name = 'books'
    paginate_by = 5

    def get_queryset(self):
        queryset = Book.objects.select_related('owner')
        self.search_query = self.request.GET.get('q', '').strip()
        if self.search_query:
            queryset = queryset.filter(
                Q(title__icontains=self.search_query) | Q(author__icontains=self.search_query)
            )
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search_query'] = self.search_query
        return context


class BookDetailView(DetailView):
    model = Book
    template_name = 'book_detail.html'
    context_object_name = 'book'


class BookCreateView(LoginRequiredMixin, CreateView):
    model = Book
    form_class = BookForm
    template_name = 'book_form.html'

    def form_valid(self, form):
        form.instance.owner = self.request.user
        messages.success(self.request, 'Book added to the exchange.')
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('book-detail', kwargs={'pk': self.object.pk})


class OwnerRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    def test_func(self):
        return self.get_object().owner_id == self.request.user.pk


class BookUpdateView(OwnerRequiredMixin, UpdateView):
    model = Book
    form_class = BookForm
    template_name = 'book_form.html'
    context_object_name = 'book'

    def form_valid(self, form):
        messages.success(self.request, 'Book details updated.')
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('book-detail', kwargs={'pk': self.object.pk})


class BookDeleteView(OwnerRequiredMixin, DeleteView):
    model = Book
    template_name = 'book_delete.html'
    context_object_name = 'book'
    success_url = reverse_lazy('book-list')

    def form_valid(self, form):
        messages.success(self.request, 'Book removed from the exchange.')
        return super().form_valid(form)
