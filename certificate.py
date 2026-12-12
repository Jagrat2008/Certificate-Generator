from PIL import Image, ImageDraw, ImageFont
import os

import csv

participants = []
seen_emails = set()

with open("registrations.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        name = row["name"].strip()
        email = row["email"].strip().lower()

        # Skip blank names or emails
        if not name or not email:
            continue

        # Skip duplicate emails
        if email in seen_emails:   #only first occurrence stays n later ones not
            continue

        seen_emails.add(email)
        participants.append({
            "name": name,
            "email": email,
            "year": row["year"].strip(),
            "branch": row["branch"].strip()
        })

print("Valid participants:")
for participant in participants:
    print(participant["name"], "-", participant["email"])

print("\nTotal valid participants:", len(participants))




# Generate certificates for all participants #
os.makedirs("certificates", exist_ok=True)

for index, participant in enumerate(participants, start=1):

    # Open a fresh certificate template
    image = Image.open("certificate_template.png").convert("RGB")
    draw = ImageDraw.Draw(image)

    name = participant["name"]

    # Set font size and maximum name width
    font_size = 115
    max_width = 1100

    # Reduce font size if the name is too long
    while font_size >= 30:
        font = ImageFont.truetype("arial.ttf", font_size)
        bbox = draw.textbbox((0, 0), name, font=font)
        text_width = bbox[2] - bbox[0]

        if text_width <= max_width:
            break

        font_size -= 2

    # Centre the participant's name
    x = (image.width - text_width) / 2 - bbox[0]
    y = 507

    draw.text((x, y), name, fill="#17365D", font=font)

    # Save individual certificate
    filename = f"certificate_{index:02d}.png"
    image.save(os.path.join("certificates", filename))

    print(f"Certificate generated for {name}")

print("\nAll certificates generated successfully!")


# Combine all certificates into one PDF #

certificate_files = sorted(
    [f for f in os.listdir("certificates") if f.endswith(".png")]
)

images = []

for file in certificate_files:
    image = Image.open(os.path.join("certificates", file))
    images.append(image.convert("RGB"))

if images:
    images[0].save(
        "certificates/all_certificates.pdf",
        save_all=True,
        append_images=images[1:]
    )

print("All certificates combined into one PDF!")