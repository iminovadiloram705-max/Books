from rest_framework.pagination import PageNumberPagination

class RestrictedPageNumberPagination(PageNumberPagination):
    page_size = 5
    page_size_query_param = 'page_size'
    allowed_page_sizes = (5, 10)

    def get_page_size(self, request):
        p = request.query_params.get(self.page_size_query_param)

        if p is None:
            return self.page_size

        try:
            p_int = int(p)
        except (TypeError, ValueError):
            return self.page_size

        if p_int in self.allowed_page_sizes:
            return p_int

        return self.page_size
