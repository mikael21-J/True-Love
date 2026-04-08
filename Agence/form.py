from django import forms

from .models import Temoignage, User


class RegisterForm(forms.ModelForm):
    class Meta:
        model = User
        fields = [
            "nom",
            "prenom",
            "surnom",
            "birthday",
            "email",
            "password",
            "profession",
            "situation_matrimoniale",
            "photo",
            "biographie",
            "localisation",
            "sexe",
            "centres_interet",
        ]
        widgets = {
            "birthday": forms.DateInput(attrs={"type": "date"}),
            "password": forms.PasswordInput(),
            "situation_matrimoniale": forms.Select(),
        }


class LoginForm(forms.Form):
    email = forms.EmailField(label="Adresse email")
    password = forms.CharField(widget=forms.PasswordInput, label="Mot de passe")


class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = [
            "nom",
            "prenom",
            "birthday",
            "profession",
            "localisation",
            "biographie",
            "situation_matrimoniale",
            "centres_interet",
        ]


class TemoignageForm(forms.ModelForm):
    class Meta:
        model = Temoignage
        fields = ["nom_user", "message"]
        widgets = {
            "message": forms.Textarea(attrs={"rows": 3}),
        }
