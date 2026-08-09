import os

# Placeholder for capture automation

def capture_pass(output_dir='data/raw'):
    os.makedirs(output_dir, exist_ok=True)
    print(f'Capturing pass and saving data to {output_dir}')
    return os.path.join(output_dir, 'pass_capture.wav')


if __name__ == '__main__':
    capture_pass()
