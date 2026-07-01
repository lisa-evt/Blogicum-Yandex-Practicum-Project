from django.db import models
from django.db.models import Count
from django.utils.timezone import now

from django.db.models import Q


class PostQuerySet(models.QuerySet):

    def _published_q(self):
        return Q(
            is_published=True,
            category__is_published=True,
            pub_date__lte=now(),
        )

    def published(self):
        return self.filter(self._published_q())

    def with_comment_count(self):
        return self.annotate(
            comment_count=Count('comments')
        ).order_by('-pub_date')

    def visible_to(self, user):
        if not user.is_authenticated:
            return self.published()
        return self.filter(
            Q(author=user) | self._published_q()
        )
