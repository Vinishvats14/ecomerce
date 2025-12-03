from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Product, Cart, CartItem, Order, OrderItem, UserInteraction
from .utils.recommender import calculate_scores
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
import pandas as pd

def get_recommendations(user):
    # 1. Get all products and their descriptions
    products = Product.objects.all()
    if not products.exists():
        return []
    
    product_ids = [p.id for p in products]
    descriptions = [p.description for p in products]
    
    # 2. Create TF-IDF matrix for products
    vectorizer = TfidfVectorizer(stop_words='english')
    tfidf_matrix = vectorizer.fit_transform(descriptions).toarray()
    
    # 3. Build user profile
    # Get products the user has interacted with (liked or purchased)
    interactions = UserInteraction.objects.filter(user=user, interaction_type__in=['LIKE', 'PURCHASE'])
    if not interactions.exists():
        # If no interactions, return random or popular products (fallback)
        return products[:5]
    
    liked_product_ids = [i.product.id for i in interactions]
    
    # Find indices of liked products
    liked_indices = [i for i, pid in enumerate(product_ids) if pid in liked_product_ids]
    
    if not liked_indices:
        return products[:5]

    # Calculate user vector as the mean of liked product vectors
    user_vector = np.mean(tfidf_matrix[liked_indices], axis=0)
    
    # 4. Calculate scores using Cython optimized function
    # Ensure types are correct for Cython
    user_vector = user_vector.astype(np.float64)
    tfidf_matrix = tfidf_matrix.astype(np.float64)
    
    scores = calculate_scores(user_vector, tfidf_matrix)
    
    # 5. Get top recommendations
    # Sort indices by score descending
    top_indices = scores.argsort()[::-1]
    
    # Filter out products already liked/purchased if desired, or just return top
    recommended_products = []
    for idx in top_indices:
        if product_ids[idx] not in liked_product_ids:
            recommended_products.append(products[int(idx)])
            if len(recommended_products) >= 5:
                break
                
    return recommended_products

def product_list(request):
    products = Product.objects.all()
    recommendations = []
    if request.user.is_authenticated:
        recommendations = get_recommendations(request.user)
        
    return render(request, 'shop/product_list.html', {
        'products': products,
        'recommendations': recommendations
    })

def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    
    # Record view interaction
    if request.user.is_authenticated:
        UserInteraction.objects.create(
            user=request.user,
            product=product,
            interaction_type='VIEW'
        )
        
    return render(request, 'shop/product_detail.html', {'product': product})

@login_required
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart, created = Cart.objects.get_or_create(user=request.user)
    cart_item, created = CartItem.objects.get_or_create(cart=cart, product=product)
    if not created:
        cart_item.quantity += 1
        cart_item.save()
    return redirect('cart_detail')

@login_required
def cart_detail(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    return render(request, 'shop/cart_detail.html', {'cart': cart})

@login_required
def like_product(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    UserInteraction.objects.create(
        user=request.user,
        product=product,
        interaction_type='LIKE'
    )
    return redirect('product_list')

@login_required
def checkout(request):
    cart, created = Cart.objects.get_or_create(user=request.user)
    total = sum(item.product.price * item.quantity for item in cart.items.all())
    
    if request.method == 'POST':
        # Create Order
        order = Order.objects.create(user=request.user, total_amount=total)
        for item in cart.items.all():
            OrderItem.objects.create(
                order=order,
                product=item.product,
                quantity=item.quantity,
                price=item.product.price
            )
            # Record purchase interaction
            UserInteraction.objects.create(
                user=request.user,
                product=item.product,
                interaction_type='PURCHASE'
            )
        
        # Clear cart
        cart.items.all().delete()
        return render(request, 'shop/checkout_success.html')
        
    return render(request, 'shop/checkout.html', {'cart': cart, 'total': total})

