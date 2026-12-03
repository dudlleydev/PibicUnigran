from django.contrib.auth.views import LoginView, LogoutView
from django.urls import reverse_lazy

from apps.accounts.forms import LoginForm

# Create your views here.
class AccountLoginView(LoginView):
    authentication_form = LoginForm
    template_name = 'accounts/user_login.html'
    redirect_authenticated_user = True
    next_page = reverse_lazy('admin:index')

class AccountLogoutView(LogoutView):
    next_page = reverse_lazy('accounts:login')