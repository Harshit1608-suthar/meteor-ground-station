from PIL import Image, ImageEnhance

# Placeholder for a simple NOAA image enhancement pipeline

def enhance_image(image_path, output_path):
    img = Image.open(image_path)
    enhancer = ImageEnhance.Contrast(img)
    enhanced = enhancer.enhance(1.5)
    enhanced.save(output_path)
    return output_path


if __name__ == '__main__':
    enhance_image('data/images/sample.png', 'data/images/enhanced_sample.png')
