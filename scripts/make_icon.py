"""icon-source.png (1024x1024) üretir. Kendi simgenle değiştirebilirsin."""
from PIL import Image, ImageDraw
im = Image.new("RGBA", (1024, 1024), "#1f5f4a")
d = ImageDraw.Draw(im)
d.polygon([(512, 150), (850, 470), (850, 860), (174, 860), (174, 470)], fill="#f6f4ef")
d.rectangle([452, 560, 572, 860], fill="#1f5f4a")
d.rectangle([452, 560, 572, 600], fill="#b3261e")
im.save("icon-source.png")
