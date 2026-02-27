from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Article

User = get_user_model()


class ArticleViewsTests(TestCase):
    def setUp(self):
        self.author = User.objects.create_user(username="author", password="password")
        self.published = Article.objects.create(
            title="Published news",
            content="Published content",
            author=self.author,
            is_published=True,
        )
        Article.objects.create(
            title="Draft news",
            content="Draft content",
            author=self.author,
            is_published=False,
        )

    def test_list_shows_only_published(self):
        response = self.client.get(reverse("news:article-list"))

        self.assertContains(response, "Published news")
        self.assertNotContains(response, "Draft news")

    def test_detail_returns_404_for_unpublished(self):
        draft = Article.objects.get(title="Draft news")

        response = self.client.get(reverse("news:article-detail", args=[draft.pk]))

        self.assertEqual(response.status_code, 404)

    def test_filter_by_title(self):
        response = self.client.get(reverse("news:article-list"), {"q": "published"})

        self.assertContains(response, "Published news")
