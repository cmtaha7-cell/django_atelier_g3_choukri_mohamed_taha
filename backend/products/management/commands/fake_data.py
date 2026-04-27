from django.core.management.base import BaseCommand
from faker import Faker
from products.models import Category,Product
import random

class Command(BaseCommand):
    help = 'Génère les données fictives pour les produits'

    def handle(self, *args,**options):
        faker=Faker('fr_FR') #Utiliser la langue française 

        #créer 5 categorie
        categories = []

        for _ in range(5):
            name = faker.unique.word().capitalize()
            slug = faker.slug(name)
            categorie = Category.objects.create(name=name,slug=slug)
            categories.append(categorie)
            self.stdout.write(f'Categorie cree avec succes:{name}')
        
        #creer des produits
        for i in range(8):
            product_name = " ".join(word.capitalize() for word in faker.words(nb=3))
            product_description = faker.paragraph(nb_sentences=4)
            product_price = faker.pydecimal(left_digits=2, right_digits=2, positive=True, min_value=5, max_value=99)

            Product.objects.create(name=product_name,
                                   description=product_description,
                                   price=product_price,
                                   stock=random.randint(1, 25),
                                   category=random.choice(categories))
            self.stdout.write(f'Produits {i+1} créé avec succès')
