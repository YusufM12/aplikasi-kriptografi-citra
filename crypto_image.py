import numpy as np
from PIL import Image
import hashlib


def image_to_array(image):
    if image.mode not in ["L", "RGB"]:
        image = image.convert("RGB")
    return np.array(image)


def generate_key_matrix(shape, key):
    key_hash = hashlib.sha256(key.encode()).digest()
    seed = int.from_bytes(key_hash[:4], "big")
    np.random.seed(seed)
    return np.random.randint(0, 256, shape, dtype=np.uint8)


def encrypt_image(image, key):
    img_array = image_to_array(image)
    key_matrix = generate_key_matrix(img_array.shape, key)
    encrypted_array = np.bitwise_xor(img_array, key_matrix)
    return Image.fromarray(encrypted_array)


def decrypt_image(image, key):
    img_array = image_to_array(image)
    key_matrix = generate_key_matrix(img_array.shape, key)
    decrypted_array = np.bitwise_xor(img_array, key_matrix)
    return Image.fromarray(decrypted_array)