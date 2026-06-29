import json
import os

def read_json_file(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        return json.loads(f.read())

data = read_json_file(r"C:\Users\aryan.patil\Desktop\Web Scraping\NYKAA.JSON")

list_of_results = []

product_page = data.get("productPage", {})
data_layer = data.get("dataLayer", {})

product = product_page.get("product", {})
product_data = data_layer.get("product", {})

result = {}

result["brand"] = product.get("brandName", "")
result["url"] = "https://www.nykaa.com/" + product.get("slug", "")
result["product_id"] = str(product.get("id", ""))
result["name"] = product.get("name", "")
result["ratings"] = float(product.get("rating", 0))
result["rated_count"] = int(product.get("ratingCount", 0))
result["main_image"] = product.get("imageUrl", "")

other_images = []

for image in product.get("parentMedia", []):
    image_url = image.get("url", "")
    if image_url and image_url != result["main_image"]:
        other_images.append(image_url)

result["other_images"] = other_images
result["price"] = float(product.get("offerPrice", 0))
result["mrp"] = float(product.get("mrp", 0))
result["discount_percentage"] = float(product.get("discount", 0))

coupon_offers = []

for offer in product.get("offers", []):
    text = ""
    if isinstance(offer, dict):
        if offer.get("title"):
            text = offer.get("title")
        elif offer.get("description"):
            text = offer.get("description")
        elif offer.get("offerText"):
            text = offer.get("offerText")

    if text:
        coupon_offers.append(text)

result["coupon_offers"] = coupon_offers

list_of_results.append(result)

# Save output to a new JSON file
output_file = os.path.join(os.getcwd(), "naykaoutput.json")

with open(output_file, "w", encoding="utf-8") as f:
    json.dump(list_of_results, f, indent=4, ensure_ascii=False)

print(f"Output saved successfully to: {output_file}")