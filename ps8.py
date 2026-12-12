# ps8.py
# Completed by: Harris Adam



# Please read the README completely before getting started
# Please make sure you read Chapter 6 of CCSPiP
# You will probably need all of these imports, with the possible exception of itertools
from pathlib import Path
from data_point import DataPoint
from kmeans import KMeans
from PIL import Image
import itertools

NUM_COLORS = 7
THUMBNAIL_SIZE = (256, 256)

# Convert every pixel of an image into a DataPoint of (R, G, B)
def image_to_data_points(image):
    rgb = image.convert("RGB")
    width, height = rgb.size
    return [DataPoint(rgb.getpixel((x, y)))
            for x, y in itertools.product(range(width), range(height))]

# Cluster the colors with k-means
def cluster_colors(points, k):
    kmeans = KMeans(k, points)
    return kmeans.run()

# Replace every pixel of the image with the closest color in the palette
# (the centroids), using Pillow's quantize() with dithering turned off
def quantize_image(image, centroids):
    palette = []
    for centroid in centroids:
        palette.extend(round(value) for value in centroid.dimensions)
    palette_image = Image.new("P", (1, 1))
    palette_image.putpalette(palette)
    return image.convert("RGB").quantize(palette=palette_image, dither=Image.Dither.NONE)

if __name__ == "__main__":
    img_path = Path(__file__).with_name('sunflowers.jpeg')
    img = Image.open(img_path.absolute())
    thumbnail = img.copy()
    thumbnail.thumbnail(THUMBNAIL_SIZE)
    
    points = image_to_data_points(thumbnail)
    clusters = cluster_colors(points, NUM_COLORS)
    centroids = [cluster.centroid for cluster in clusters]
    # quantize the original image, not the thumbnail
    posterized_img = quantize_image(img, centroids)

    # you need to define posterized_img before this
    posterized_img.save(Path(__file__).with_name('sunflowers_quantized.png'))
    posterized_img.show()
