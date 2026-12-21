from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from .models import Genre, Movie, Watchlist

class StreamingTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="tester", password="StrongPass123!")
        self.genre = Genre.objects.create(name="Action", slug="action")
        self.movie = Movie.objects.create(
            title="Test Movie",
            slug="test-movie",
            description="A test movie.",
            content_type="MOVIE",
            release_year=2026,
            rating=4.0,
            age_rating="13+",
        )
        self.movie.genres.add(self.genre)

    def test_home_loads(self):
        response = self.client.get(reverse("home"))
        self.assertEqual(response.status_code, 200)

    def test_movie_detail_loads(self):
        response = self.client.get(self.movie.get_absolute_url())
        self.assertEqual(response.status_code, 200)

    def test_watch_requires_login(self):
        response = self.client.get(reverse("watch_movie", kwargs={"slug": self.movie.slug}))
        self.assertRedirects(response, f"{reverse('login')}?next=/watch/{self.movie.slug}/")

    def test_watchlist_requires_post(self):
        self.client.login(username="tester", password="StrongPass123!")
        response = self.client.post(
            reverse("toggle_watchlist", kwargs={"slug": self.movie.slug})
        )
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Watchlist.objects.filter(user=self.user, movie=self.movie).exists())


    def test_search_paginates_results_and_keeps_query(self):
        for index in range(25):
            Movie.objects.create(
                title=f"Test Movie {index:02d}",
                slug=f"test-movie-{index:02d}",
                description="A searchable test title.",
                content_type="MOVIE",
                release_year=2026,
                age_rating="13+",
            )
        response = self.client.get(reverse("search"), {"q": "Test", "page": 2})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["query"], "Test")
        self.assertEqual(len(response.context["results"]), 2)
        self.assertTrue(response.context["page_obj"].has_previous())
        self.assertEqual(response.context["page_obj"].number, 2)

    def test_search_invalid_page_falls_back_to_first_page(self):
        response = self.client.get(reverse("search"), {"q": "Test", "page": "not-a-number"})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["page_obj"].number, 1)
