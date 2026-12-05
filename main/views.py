from django.shortcuts import render, redirect
from .models import Product, Category
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.http import FileResponse, HttpResponse
from django.core.files.storage import FileSystemStorage
from django.conf import settings
from .forms import DocumentForm

from docx import Document

import os


def product_list(request):
    products = Product.objects.filter(available=True)
    categories = Category.objects.all()

    category_slug = request.GET.get("category")
    selected_sort = request.GET.get("sort", "-price")
    search_query = request.GET.get("search", "")

    if category_slug:
        products = products.filter(category__slug=category_slug)

    if search_query:
        products = products.filter(name__icontains=search_query)

    if selected_sort == "image":
        products = products.exclude(image='').exclude(image__isnull=True)
        products = products.order_by("-price")
    elif selected_sort in ["price", "-price", "name"]:
        products = products.order_by(selected_sort)

    paginator = Paginator(products, 8)
    page_obj = paginator.get_page(request.GET.get("page"))

    return render(request, "main/store/product_list.html", {
        "categories": categories,
        "selected_category": category_slug,
        "selected_sort": selected_sort,
        "search_query": search_query,
        "page_obj": page_obj,
    })















def test1(request):
    request.session["visits"] = request.session.get("visits", 0) + 1

    response = render(request, "main/test1.html", {
        "visits": request.session["visits"],
    })
    response.set_cookie("username", "Alex", max_age=3600)
    response.set_cookie("fav_color", "deeppink", max_age=3600, secure=True, httponly=True)
    return response

def test2(request):
    username = request.COOKIES.get("username", "Cookie не найден")
    visits = request.session.get("visits", 0)
    fav_color = request.COOKIES.get("fav_color", "black")
    return render(request, "main/test2.html", {
        "username": username,
        "visits": visits,
        "fav_color": fav_color
    })

def test3(request):
    request.session.delete()
    response = render(request, "main/test3.html")
    response.delete_cookie("username", "fav_color")
    return response

def upload_document(request):
    if request.method == 'POST':
        form = DocumentForm(request.POST, request.FILES)

        if form.is_valid():
            file = request.FILES['file']
            extension = os.path.splitext(file.name)[1].lower()

            if extension == '.pdf':
                return FileResponse(file, content_type='application/pdf')

            elif extension == '.docx':
                document = Document(file)
                paragraphs = [p.text for p in document.paragraphs]

                return render(request, 'main/document_view.html', {
                    'paragraphs': paragraphs
                })

    else:
        form = DocumentForm()

    return render(request, 'main/document_upload.html', {'form': form})


from django.shortcuts import render
from django.conf import settings
from django.core.files.storage import FileSystemStorage
from .services.pdf_converter import pdf_to_html

def pdf_upload(request):
    html_content = None

    if request.method == "POST":
        uploaded_file = request.FILES.get("pdf_file")

        if uploaded_file and uploaded_file.name.lower().endswith(".pdf"):
            fs = FileSystemStorage(
                location=settings.MEDIA_ROOT / "pdfs",
                base_url=settings.MEDIA_URL + "pdfs/"
            )

            filename = fs.save(uploaded_file.name, uploaded_file)
            file_path = fs.path(filename)

            html_content = pdf_to_html(file_path)

    return render(request, "main/pdf_upload.html", {
        "html_content": html_content
    })