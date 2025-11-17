from django.contrib.sites.models import Site
from allauth.socialaccount.models import SocialApp

site = Site.objects.get(pk=1)
apps = {'google': 'Google', 'github': 'GitHub', 'facebook': 'Facebook'}

for prov, name in apps.items():
    app, created = SocialApp.objects.get_or_create(
        provider=prov,
        defaults={'name': name, 'client_id': '', 'secret': '', 'key': ''}
    )
    app.sites.add(site)
    print(prov + (': created' if created else ': exists'))
