from PIL import Image

# Placeholder for splitting RGB channels from NOAA image data

def split_channels(image_path):
    img = Image.open(image_path)
    r, g, b = img.split()
    return r, g, b


if __name__ == '__main__':
    print(split_channels('data/images/sample.png'))
