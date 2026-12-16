import logging

from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView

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
