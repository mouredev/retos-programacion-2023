# url = "https://ejemplo.com?artista=Guns+N+Roses&album=Use+Your+Illusion"
# url = "https://ejemplo.com?operacion=a=b"
url = "https://retosdeprogramacion.com?year=2023&challenge=0"


def url_params(url: str) -> list:

    if "?" in url:
        before, sep, params = url.partition("?")

        params = params.replace("+", " ")
        variables = []

        var = params.split("&")
        for v in var:
            # obtener valor de la derecha [-1] // con maxsplit se obtiene el maximo de izquireda a derecha
            variables.append(v.split("=", maxsplit=1)[-1])
        return variables
    else:
        return []


print(url_params(url))
