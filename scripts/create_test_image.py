from PIL import Image
img = Image.new('RGB', (224, 224), (255, 0, 0))
img.save('uploads/test_upload.jpg', 'JPEG')
print('created uploads/test_upload.jpg')
