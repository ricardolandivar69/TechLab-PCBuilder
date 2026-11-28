from django.conf import settings
from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_GET, require_http_methods, require_POST
from .catalog import DEFAULT_SELECTION
from .domain import calculate_build
from .forms import BuildForm
from .gallery import get_gallery, get_hardware
from .pdf_export import render_quote_pdf


@require_http_methods(["GET", "POST"])
def index(request):
    if request.method == "POST":
        form = BuildForm(request.POST)
    else:
        form = BuildForm(initial=DEFAULT_SELECTION)

    summary = None
    if form.is_valid():
        summary = calculate_build(form.cleaned_data, premium=settings.PRODUCT_FEATURES["compatibility_check"])
    elif request.method == "GET":
        summary = calculate_build(DEFAULT_SELECTION, premium=settings.PRODUCT_FEATURES["compatibility_check"])

    return render(
        request,
        "builder/index.html",
        {
            "form": form,
            "summary": summary,
            "variant": settings.PRODUCT_VARIANT,
            "features": settings.PRODUCT_FEATURES,
            "gallery": get_gallery(),
            "hardware": get_hardware(),
        },
    )


@require_POST
def quote_pdf(request):
    if not settings.PRODUCT_FEATURES["pdf_export"]:
        return HttpResponse("Exportacion de PDF disponible solo en Premium.", status=403)
    form = BuildForm(request.POST)
    if not form.is_valid():
        return HttpResponse("Seleccion incompleta o invalida.", status=400)
    summary = calculate_build(form.cleaned_data, premium=settings.PRODUCT_FEATURES["compatibility_check"])
    if not summary["compatible"]:
        return render(
            request,
            "builder/pdf_incompatible.html",
            {"issues": summary["issues"], "variant": settings.PRODUCT_VARIANT},
            status=422,
        )
    result = render_quote_pdf(summary)
    response = HttpResponse(result, content_type="application/pdf")
    response["Content-Disposition"] = 'attachment; filename="TechLab_PCBuilder_Cotizacion.pdf"'
    return response


@require_GET
def health(request):
    return JsonResponse({"status": "ok", "variant": settings.PRODUCT_VARIANT})
