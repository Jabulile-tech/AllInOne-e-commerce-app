from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from store.views import home_view, reddit_feed

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home_view, name='home'),
    path('accounts/', include('accounts.urls', namespace='accounts')),
    path('store/', include('store.urls', namespace='store')),
    path('api/', include('store.api_urls')),
    path('reddit/', reddit_feed, name='reddit_feed_top'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
