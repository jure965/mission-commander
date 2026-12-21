import logging

from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect
from django.views.generic import TemplateView
from django.views.generic.base import View

from rss.utils.search_engine import search_engines

logger = logging.getLogger(__name__)


class SearchView(LoginRequiredMixin, TemplateView):
    template_name = "search/search.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["title"] = "Search"

        # Get search query from GET parameters
        query = self.request.GET.get("q", "")
        context["query"] = query

        # If there's a query, search for torrents
        if query:
            se = search_engines["nyaasi"]()
            context["results"] = se.search(q=query)
        else:
            context["results"] = []

        return context


class PrepareDownloadView(LoginRequiredMixin, TemplateView):
    template_name = "search/download.html"

    def post(self, request, *args, **kwargs):
        context = self.get_context_data(**kwargs)
        return self.render_to_response(context)


class DownloadView(LoginRequiredMixin, View):
    def post(self, request, *args, **kwargs):
        # todo: add logic for adding torrents
        # data = self.request.POST
        return redirect("torrent-list")
