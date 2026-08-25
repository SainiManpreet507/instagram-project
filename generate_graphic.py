from PIL import Image, ImageDraw, ImageFont
import textwrap

def create_quote_story(quote, author, output_filename="story.png"):
    width, height = 1080, 1920
    image = Image.new("RGB", (width, height), color="#0f172a")
    draw = ImageDraw.Draw(image)

    box_margin = 80
    box_top = 600
    box_bottom = 1320
    draw.rounded_rectangle(
        [box_margin, box_top, width - box_margin, box_bottom],
        radius=30,
        fill="#1e293b",
        outline="#38bdf8",
        width=4
    )

    try:
        font_quote = ImageFont.truetype("arial.ttf", 48)
        font_author = ImageFont.truetype("arial.ttf", 36)
        font_brand = ImageFont.truetype("arial.ttf", 28)
    except IOError:
        font_quote = font_author = font_brand = ImageFont.load_default()

    wrapped_quote = textwrap.fill(f'"{quote}"', width=28)

    draw.text((width // 2, 450), "DAILY MOTIVATION", fill="#38bdf8", font=font_brand, anchor="mm")
    draw.multiline_text((width // 2, 900), wrapped_quote, fill="#ffffff", font=font_quote, anchor="mm", align="center", spacing=15)
    draw.text((width // 2, 1200), f"- {author}", fill="#94a3b8", font=font_author, anchor="mm")

    image.save(output_filename)
    print(f"Successfully generated: {output_filename}")

create_quote_story("Consistency is what transforms average into excellence.", "SkyChat Insights")
git init
git add .
git commit -m "Added python graphic generator script"
git branch -M main
git remote add origin https://github.com/SainiManpreet507/instagram-project.git
git push -u origin main
create_quote_story("Consistency is what transforms average into excellence.", "SkyChat Insights")
git init
git add .
git commit -m "Added python graphic generator script"
git branch -M main
git remote add origin https://github.com/SainiManpreet507/instagram-project.git
git push -u origin main

create_quote_story("Consistency is what transforms average into excellence.",
create_quote_story("Consistency is what transforms average into excellence.", "SkyChat Insights")
