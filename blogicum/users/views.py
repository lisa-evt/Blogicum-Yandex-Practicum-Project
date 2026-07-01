from blog.models import Post, User
from django.contrib.auth import get_user_model
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse
from django.views.generic import ListView, UpdateView
from django.views.generic.detail import SingleObjectMixin
from blog.constants import POSTS_PER_PAGE

User = get_user_model()


class ProfileDetailView(SingleObjectMixin, ListView):
    template_name = 'blog/profile.html'
    slug_field = 'username'
    slug_url_kwarg = 'username'
    context_object_name = 'profile'
    paginate_by = POSTS_PER_PAGE

    def get(self, request, *args, **kwargs):
        self.object = self.get_object(queryset=User.objects.all())
        return super().get(request, *args, **kwargs)

    def get_queryset(self):
        posts = Post.objects.filter(author=self.object)
        if self.request.user == self.object:
            return posts.with_comment_count()
        return posts.published().with_comment_count()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['profile'] = self.object
        return context


class ProfileUpdateView(LoginRequiredMixin, UpdateView):
    model = User
    template_name = 'blog/user.html'
    fields = ['first_name', 'last_name', 'username', 'email']

    def get_success_url(self):
        return reverse('users:profile', args=(self.request.user.username,))

    def get_object(self):
        return self.request.user
