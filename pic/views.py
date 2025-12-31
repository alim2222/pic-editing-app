from django.shortcuts import render
from PIL import Image, ImageEnhance
from django.core.files.storage import FileSystemStorage

def image_editor(request):
    image_url = None

    if request.method == 'POST':
        img = request.FILES['image']

        brightness = float(request.POST.get('brightness'))
        contrast = float(request.POST.get('contrast'))
        sharpness = float(request.POST.get('sharpness'))
        color = float(request.POST.get('color'))

        image = Image.open(img)

        image = ImageEnhance.Brightness(image).enhance(brightness)
        image = ImageEnhance.Contrast(image).enhance(contrast)
        image = ImageEnhance.Sharpness(image).enhance(sharpness)
        image = ImageEnhance.Color(image).enhance(color)

        fs = FileSystemStorage()
        filename = fs.save(img.name, img)
        filepath = fs.path(filename)

        image.save(filepath)

        image_url = fs.url(filename)

    return render(request, 'editor.html', {'image': image_url})
