from PIL import Image, ImageDraw

########## AGENTS #############
def create_circle(path, color, size=16):
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    draw.ellipse(
        [0, 0, size - 1, size - 1],
        fill=color
    )

    img.save(path)

create_circle(
    r"C:\Users\emanu\OneDrive\Documentos\PCA\violet-starter-kit\images\severe_blue.png",
    color = (2, 12, 87),
    size = 16
)

create_circle(
    r"C:\Users\emanu\OneDrive\Documentos\PCA\violet-starter-kit\images\high_blue.png",
    color = (6, 21, 158),
    size = 16
)

create_circle(
    r"C:\Users\emanu\OneDrive\Documentos\PCA\violet-starter-kit\images\medium_blue.png",
    color = (42, 159, 212),
    size=16
)

create_circle(
    r"C:\Users\emanu\OneDrive\Documentos\PCA\violet-starter-kit\images\white_circle.png",
    color = (255, 255, 255, 255),
    size = 16
)

create_circle(
    r"C:\Users\emanu\OneDrive\Documentos\PCA\violet-starter-kit\images\medium_red.png",
    color = (232, 90, 98),
    size = 16
)

create_circle(
    r"C:\Users\emanu\OneDrive\Documentos\PCA\violet-starter-kit\images\high_red.png",
    color = (224, 49, 59),
    size = 16
)

create_circle(
    r"C:\Users\emanu\OneDrive\Documentos\PCA\violet-starter-kit\images\severe_red.png",
    color = (153, 0, 8),
    size = 16
)





############# SITES ###########

def create_site(path, color, size=150, border_width=8):
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    draw.rectangle(
        [
            border_width // 2,
            border_width // 2,
            size - border_width // 2 - 1,
            size - border_width // 2 - 1
        ],
        outline=color,
        width=border_width
    )

    img.save(path)

create_site(
    r"C:\Users\emanu\OneDrive\Documentos\PCA\violet-starter-kit\images\blue_site.png",
    color=(0, 120, 255, 255),
    size=150,
    border_width=8
)

create_site(
    r"C:\Users\emanu\OneDrive\Documentos\PCA\violet-starter-kit\images\red_site.png",
    color=(255, 40, 20, 255),
    size=150,
    border_width=8
)

create_site(
    r"C:\Users\emanu\OneDrive\Documentos\PCA\violet-starter-kit\images\neutral_site.png",
    color=(255, 255, 255, 255),
    size=150,
    border_width=8
)