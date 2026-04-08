from datetime import date

from django.db import models


class SituationMatrimoniale(models.Model):
    libelle = models.CharField(max_length=50)

    def __str__(self):
        return self.libelle


class CentreInteret(models.Model):
    nom = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.nom


class User(models.Model):
    SERVICE_JEUNE = "jeune"
    SERVICE_ADULTE = "adulte"
    SERVICE_SENIOR = "senior"
    SERVICE_CHOICES = [
        (SERVICE_JEUNE, "Rencontre Jeune (17-23)"),
        (SERVICE_ADULTE, "Rencontre Adulte (23-50)"),
        (SERVICE_SENIOR, "Rencontre Senior (50 et +)"),
    ]
    SEXE_CHOICES = [("H", "Homme"), ("F", "Femme")]

    nom = models.CharField(max_length=50)
    prenom = models.CharField(max_length=50)
    surnom = models.CharField(max_length=50, blank=True)
    birthday = models.DateField(null=True, blank=True)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=50)
    profession = models.CharField(max_length=100, blank=True)
    situation_matrimoniale = models.ForeignKey(
        SituationMatrimoniale, on_delete=models.SET_NULL, null=True
    )
    photo = models.ImageField(upload_to="users/", null=True, blank=True)
    biographie = models.TextField(blank=True, null=True)
    sexe = models.CharField(max_length=1, choices=SEXE_CHOICES, null=True, blank=True)
    centres_interet = models.ManyToManyField(CentreInteret, blank=True)
    localisation = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return f"{self.prenom} {self.nom}"

    def age(self):
        if self.birthday:
            today = date.today()
            return today.year - self.birthday.year - (
                (today.month, today.day) < (self.birthday.month, self.birthday.day)
            )
        return None

    def service_age(self):
        age = self.age()
        if age is None:
            return None
        if 17 <= age <= 23:
            return self.SERVICE_JEUNE
        if 23 <= age <= 50:
            return self.SERVICE_ADULTE
        if age >= 50:
            return self.SERVICE_SENIOR
        return None

    def service_age_label(self):
        return dict(self.SERVICE_CHOICES).get(self.service_age(), "Hors catégorie")


class Temoignage(models.Model):
    nom_user = models.ForeignKey(User, on_delete=models.CASCADE)
    message = models.TextField()
    date_publication = models.DateTimeField(auto_now_add=True)
    rating = models.IntegerField(choices=[(i, str(i)) for i in range(6)], default=0)

    def __str__(self):
        return f"{self.nom_user} {self.rating} - ({self.date_publication})"
