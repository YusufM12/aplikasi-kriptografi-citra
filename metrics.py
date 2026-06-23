import numpy as np
import matplotlib.pyplot as plt
from skimage.metrics import peak_signal_noise_ratio
from skimage.metrics import structural_similarity


def calculate_entropy(image):
    img_array = np.array(image.convert("L"))
    histogram, _ = np.histogram(img_array, bins=256, range=(0, 256), density=True)
    histogram = histogram[histogram > 0]
    entropy = -np.sum(histogram * np.log2(histogram))
    return entropy


def calculate_npcr(original_image, encrypted_image):
    original = np.array(original_image.convert("RGB"))
    encrypted = np.array(encrypted_image.convert("RGB"))

    if original.shape != encrypted.shape:
        encrypted_image = encrypted_image.resize(original_image.size)
        encrypted = np.array(encrypted_image.convert("RGB"))

    different_pixels = np.sum(original != encrypted)
    total_pixels = original.size
    npcr = (different_pixels / total_pixels) * 100
    return npcr


def calculate_uaci(original_image, encrypted_image):
    original = np.array(original_image.convert("RGB"), dtype=np.float64)
    encrypted = np.array(encrypted_image.convert("RGB"), dtype=np.float64)

    if original.shape != encrypted.shape:
        encrypted_image = encrypted_image.resize(original_image.size)
        encrypted = np.array(encrypted_image.convert("RGB"), dtype=np.float64)

    uaci = np.mean(np.abs(original - encrypted) / 255) * 100
    return uaci


def plot_histogram(image, title):
    img_array = np.array(image)

    fig, ax = plt.subplots()

    if len(img_array.shape) == 2:
        ax.hist(img_array.ravel(), bins=256, color="gray", alpha=0.8, label="Grayscale")
    else:
        ax.hist(img_array[:, :, 0].ravel(), bins=256, alpha=0.5, label="Red")
        ax.hist(img_array[:, :, 1].ravel(), bins=256, alpha=0.5, label="Green")
        ax.hist(img_array[:, :, 2].ravel(), bins=256, alpha=0.5, label="Blue")

    ax.set_title(title)
    ax.set_xlabel("Nilai Piksel")
    ax.set_ylabel("Frekuensi")
    ax.legend()

    return fig


def calculate_psnr(original_image, encrypted_image):

    original = np.array(original_image.convert("RGB"))
    encrypted = np.array(encrypted_image.convert("RGB"))

    return peak_signal_noise_ratio(
        original,
        encrypted,
        data_range=255
    )


def calculate_ssim(original_image, encrypted_image):

    original = np.array(original_image.convert("RGB"))
    encrypted = np.array(encrypted_image.convert("RGB"))

    score = structural_similarity(
        original,
        encrypted,
        channel_axis=2,
        data_range=255
    )

    return score