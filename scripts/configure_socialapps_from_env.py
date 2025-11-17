import os
from django.contrib.sites.models import Site
from allauth.socialaccount.models import SocialApp

site = Site.objects.get(pk=1)

providers = {
    'google': ('GOOGLE_CLIENT_ID', 'GOOGLE_CLIENT_SECRET'),
    'github': ('GITHUB_CLIENT_ID', 'GITHUB_CLIENT_SECRET'),
    'facebook': ('FACEBOOK_CLIENT_ID', 'FACEBOOK_CLIENT_SECRET'),
}

for provider, (id_key, secret_key) in providers.items():
    client_id = os.getenv(id_key, '')
    client_secret = os.getenv(secret_key, '')

    app, created = SocialApp.objects.get_or_create(provider=provider, defaults={'name': provider.capitalize(), 'client_id': client_id, 'secret': client_secret, 'key': ''})
    # attach to site if not already attached
    if site not in app.sites.all():
        app.sites.add(site)

    changed = False
    if client_id and app.client_id != client_id:
        app.client_id = client_id
        changed = True
    if client_secret and app.secret != client_secret:
        app.secret = client_secret
        changed = True

    if changed:
        app.save()

    status = []
    if created:
        status.append('created')
    if changed:
        status.append('updated')
    if not status:
        status.append('no-change')

    print(f"{provider}: {'/'.join(status)} (client_id set: {'yes' if app.client_id else 'no'})")

print('\nNote: If environment variables are empty, provide credentials via the admin at /admin/.')
