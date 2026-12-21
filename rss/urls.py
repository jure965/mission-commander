from django.urls import path, reverse_lazy
from django.views.generic import RedirectView

from rss.views import (
    FeedListView,
    FeedCreateView,
    FeedUpdateView,
    FeedDeleteView,
    ClientListView,
    ClientCreateView,
    LoginView,
    LogoutView,
    SetupView,
    ClientUpdateView,
    ClientDeleteView,
    TorrentListView,
    TorrentDetailView,
    FeedCheckView,
    TorrentUpdateView,
    TorrentDeleteView,
    TorrentCreateView,
    SearchView,
    PrepareDownloadView,
    DownloadView,
)

urlpatterns = [
    path("", RedirectView.as_view(url=reverse_lazy("feed-list")), name="root"),
    path("feeds/", FeedListView.as_view(), name="feed-list"),
    path("feed/add/", FeedCreateView.as_view(), name="feed-add"),
    path("feed/check/", FeedCheckView.as_view(), name="feed-check"),
    path("feed/<int:pk>/", FeedUpdateView.as_view(), name="feed-update"),
    path("feed/<int:pk>/delete/", FeedDeleteView.as_view(), name="feed-delete"),
    path("client/", ClientListView.as_view(), name="client-list"),
    path("client/add/", ClientCreateView.as_view(), name="client-add"),
    path("client/<int:pk>/", ClientUpdateView.as_view(), name="client-update"),
    path("client/<int:pk>/delete/", ClientDeleteView.as_view(), name="client-delete"),
    path("torrent/", TorrentListView.as_view(), name="torrent-list"),
    path("torrent/add/", TorrentCreateView.as_view(), name="torrent-add"),
    path("torrent/<int:pk>/", TorrentDetailView.as_view(), name="torrent-detail"),
    path(
        "torrent/<int:pk>/update/", TorrentUpdateView.as_view(), name="torrent-update"
    ),
    path(
        "torrent/<int:pk>/delete/", TorrentDeleteView.as_view(), name="torrent-delete"
    ),
    path("login/", LoginView.as_view(), name="login"),
    path("logout/", LogoutView.as_view(), name="logout"),
    path("setup/", SetupView.as_view(), name="setup"),
    path("search/", SearchView.as_view(), name="search"),
    path(
        "search/prepare/", PrepareDownloadView.as_view(), name="search-prepare-download"
    ),
    path("search/download/", DownloadView.as_view(), name="search-download"),
]
