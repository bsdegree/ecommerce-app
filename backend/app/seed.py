from sqlalchemy import select

from app.database import async_session
from app.models.product import Category, Product
from app.models.user import User
from app.utils.security import hash_password

CATEGORIES = [
    {"name": "Electronics", "slug": "electronics", "description": "Phones, laptops, and gadgets"},
    {"name": "Clothing", "slug": "clothing", "description": "Men's and women's fashion"},
    {"name": "Home & Kitchen", "slug": "home-kitchen", "description": "Furniture and appliances"},
    {"name": "Books", "slug": "books", "description": "Fiction, non-fiction, and more"},
    {"name": "Sports", "slug": "sports", "description": "Equipment and activewear"},
]

PRODUCTS = [
    {
        "name": "Wireless Bluetooth Headphones",
        "slug": "wireless-bluetooth-headphones",
        "description": "Premium noise-cancelling headphones with 30-hour battery life, deep bass, and crystal-clear audio. Perfect for music lovers and professionals.",
        "price": 79.99,
        "compare_at_price": 129.99,
        "stock": 150,
        "category_slug": "electronics",
        "is_featured": True,
        "image_url": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=500",
    },
    {
        "name": "Smart Watch Pro",
        "slug": "smart-watch-pro",
        "description": "Advanced fitness tracker with heart rate monitor, GPS, and 7-day battery life. Water-resistant and compatible with iOS and Android.",
        "price": 199.99,
        "compare_at_price": 249.99,
        "stock": 75,
        "category_slug": "electronics",
        "is_featured": True,
        "image_url": "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=500",
    },
    {
        "name": "Laptop Stand Adjustable",
        "slug": "laptop-stand-adjustable",
        "description": "Ergonomic aluminum laptop stand with adjustable height and angle. Compatible with all laptops up to 17 inches.",
        "price": 45.99,
        "stock": 200,
        "category_slug": "electronics",
        "is_featured": False,
        "image_url": "https://images.unsplash.com/photo-1527864550417-7fd91fc51a46?w=500",
    },
    {
        "name": "Classic Denim Jacket",
        "slug": "classic-denim-jacket",
        "description": "Timeless denim jacket with a modern fit. Made from premium cotton with brass button closures.",
        "price": 89.99,
        "compare_at_price": 120.00,
        "stock": 100,
        "category_slug": "clothing",
        "is_featured": True,
        "image_url": "https://images.unsplash.com/photo-1551028719-00167b16eac5?w=500",
    },
    {
        "name": "Running Shoes Ultra",
        "slug": "running-shoes-ultra",
        "description": "Lightweight running shoes with responsive cushioning and breathable mesh upper. Ideal for daily runs and marathons.",
        "price": 129.99,
        "compare_at_price": 159.99,
        "stock": 120,
        "category_slug": "sports",
        "is_featured": True,
        "image_url": "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=500",
    },
    {
        "name": "Organic Cotton T-Shirt",
        "slug": "organic-cotton-tshirt",
        "description": "Soft and sustainable organic cotton t-shirt. Available in multiple colors. Pre-shrunk and fade-resistant.",
        "price": 29.99,
        "stock": 300,
        "category_slug": "clothing",
        "is_featured": False,
        "image_url": "https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?w=500",
    },
    {
        "name": "Stainless Steel Water Bottle",
        "slug": "stainless-steel-water-bottle",
        "description": "Double-wall vacuum insulated water bottle. Keeps drinks cold for 24 hours or hot for 12 hours. BPA-free.",
        "price": 24.99,
        "stock": 250,
        "category_slug": "sports",
        "is_featured": False,
        "image_url": "https://images.unsplash.com/photo-1602143407151-7111542de6e8?w=500",
    },
    {
        "name": "Modern Desk Lamp",
        "slug": "modern-desk-lamp",
        "description": "LED desk lamp with adjustable brightness and color temperature. Touch control and USB charging port.",
        "price": 39.99,
        "compare_at_price": 54.99,
        "stock": 180,
        "category_slug": "home-kitchen",
        "is_featured": True,
        "image_url": "https://images.unsplash.com/photo-1507473885765-e6ed057ab6fe?w=500",
    },
    {
        "name": "Bestselling Novel Collection",
        "slug": "bestselling-novel-collection",
        "description": "Curated collection of 5 bestselling novels from award-winning authors. Perfect gift for book lovers.",
        "price": 49.99,
        "compare_at_price": 74.95,
        "stock": 60,
        "category_slug": "books",
        "is_featured": False,
        "image_url": "https://images.unsplash.com/photo-1512820790803-83ca734da794?w=500",
    },
    {
        "name": "Ceramic Coffee Mug Set",
        "slug": "ceramic-coffee-mug-set",
        "description": "Set of 4 handcrafted ceramic coffee mugs. Microwave and dishwasher safe. 12oz capacity each.",
        "price": 34.99,
        "stock": 140,
        "category_slug": "home-kitchen",
        "is_featured": False,
        "image_url": "https://images.unsplash.com/photo-1514228742587-6b1558fcca3d?w=500",
    },
    {
        "name": "Yoga Mat Premium",
        "slug": "yoga-mat-premium",
        "description": "Non-slip yoga mat with alignment lines. 6mm thick with carrying strap. Eco-friendly TPE material.",
        "price": 39.99,
        "stock": 90,
        "category_slug": "sports",
        "is_featured": False,
        "image_url": "https://images.unsplash.com/photo-1601925260368-ae2f83cf8b7f?w=500",
    },
    {
        "name": "Wireless Charging Pad",
        "slug": "wireless-charging-pad",
        "description": "Fast wireless charger compatible with all Qi-enabled devices. Slim design with LED indicator.",
        "price": 19.99,
        "stock": 220,
        "category_slug": "electronics",
        "is_featured": False,
        "image_url": "https://images.unsplash.com/photo-1586816879360-004f5b0c51e3?w=500",
    },
]


async def seed_data():
    async with async_session() as session:
        existing = await session.execute(select(User).where(User.email == "admin@shophub.com"))
        if existing.scalar_one_or_none():
            return

        admin = User(
            email="admin@shophub.com",
            username="admin",
            hashed_password=hash_password("admin123456"),
            full_name="Admin User",
            is_admin=True,
        )
        demo_user = User(
            email="user@shophub.com",
            username="demouser",
            hashed_password=hash_password("user123456"),
            full_name="Demo User",
        )
        session.add_all([admin, demo_user])
        await session.flush()

        category_map = {}
        for cat_data in CATEGORIES:
            category = Category(**cat_data)
            session.add(category)
            await session.flush()
            category_map[cat_data["slug"]] = category.id

        for prod_data in PRODUCTS:
            cat_slug = prod_data.pop("category_slug")
            prod_data["category_id"] = category_map.get(cat_slug)
            product = Product(**prod_data)
            session.add(product)

        await session.commit()
