from django.test import TestCase
from django.urls import reverse

from .models import Category, Commande, Ingredient, Product


class ProductAndCommandeTests(TestCase):
    def setUp(self):
        self.category = Category.objects.create(Cat_Name="Boissons")
        self.ingredient = Ingredient.objects.create(Ing_Name="Citron")
        self.product = Product.objects.create(
            Prd_Name="Limonade",
            Price="250.00",
            category=self.category,
        )
        self.product.ingredients.add(self.ingredient)

    def test_product_list_renders(self):
        response = self.client.get("/list_produits/")

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Limonade")

    def test_search_by_product_name(self):
        response = self.client.get(reverse("listing"), {"search": "Limon"})

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Limonade")

    def test_search_by_ingredient(self):
        response = self.client.get(reverse("listing"), {"search": "Citron"})

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Limonade")

    def test_edit_order_redirects_to_list(self):
        order = Commande.objects.create(
            Description_cmd="Une limonade",
            Produit_cmd=self.product,
        )

        response = self.client.post(
            reverse("CmdEdit", args=[order.id]),
            {
                "Description_cmd": "Deux limonades",
                "Date_cmd": "2026-12-01",
                "Produit_cmd": self.product.id,
            },
        )

        self.assertRedirects(response, reverse("CmdList"))
        order.refresh_from_db()
        self.assertEqual(order.Description_cmd, "Deux limonades")

    def test_delete_order_redirects_to_list_and_removes_order(self):
        order = Commande.objects.create(
            Description_cmd="Une limonade",
            Produit_cmd=self.product,
        )

        response = self.client.get(reverse("deletecmd", args=[order.id]))

        self.assertRedirects(response, reverse("CmdList"))
        self.assertFalse(Commande.objects.filter(id=order.id).exists())
