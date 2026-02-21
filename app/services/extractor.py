def extract_text_and_image(messages):
    text_parts = []
    image_parts = []

    for msg in messages:
        for part in msg.content:
            if part.type == "text" and part.text:
                text_parts.append(part.text)

            if part.type == "image_url" and part.image_url:
                if isinstance(part.image_url, dict):
                    image_parts.append(part.image_url.get("url"))
                elif hasattr(part.image_url, "url"):
                    image_parts.append(part.image_url.url)
                elif isinstance(part.image_url, str):
                    image_parts.append(part.image_url)

    return " ".join(text_parts), image_parts
