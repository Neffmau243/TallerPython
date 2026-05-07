from dataclasses import dataclass

from fastapi import Query


@dataclass(frozen=True)
class PaginationParams:
    page: int
    per_page: int

    @property
    def offset(self) -> int:
        return (self.page - 1) * self.per_page


def get_pagination_params(
    page: int = Query(1, ge=1, description="Pagina solicitada. Empieza en 1."),
    per_page: int = Query(100, ge=1, le=500, description="Elementos por pagina."),
) -> PaginationParams:
    return PaginationParams(page=page, per_page=per_page)
