from django.test import TestCase
from django.urls import reverse

from .models import Category, Product

def make_product(category, name, slug, price=100, **extra):
    return Product.objects.create(
        name=name, slug=slug, price=price, category=category, **extra
    )

class CategoryModelTest(TestCase):
    def test_str(self):
        self.assertEqual(str(Category(name="Книги")), "Книги")

class ProductModelTest(TestCase):
    def test_available_by_default(self):
        category = Category.objects.create(name="Электроника", slug="electronics")
        product = make_product(category, "Смартфон", "smartfon", 50000)
        self.assertTrue(product.available)

class ProductListViewTest(TestCase):
    def setUp(self):
        self.books = Category.objects.create(name="Книги", slug="books")
        self.games = Category.objects.create(name="Игры", slug="games")
        for i in range(10):
            make_product(self.books, f"Книга {i}", f"kniga-{i}", price=100 + i)
        make_product(self.games, "Шахматы", "shakhmaty", price=50)
        self.url = reverse("product_list") 

    def test_filter_by_category(self):
        response = self.client.get(self.url, {"category": "books"})
        page = response.context["page_obj"]
        self.assertEqual(page.paginator.count, 10)
        self.assertTrue(all(p.category == self.books for p in page.paginator.object_list))