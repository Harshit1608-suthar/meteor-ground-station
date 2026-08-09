from processing.utils import ensure_dir
from processing.enhance import enhance_image

# Placeholder for processing a captured pass

def process_pass(input_image, output_dir='gallery/best_images'):
    ensure_dir(output_dir)
    output_path = f'{output_dir}/processed.png'
    enhance_image(input_image, output_path)
    return output_path


if __name__ == '__main__':
    print(process_pass('data/images/sample.png'))
