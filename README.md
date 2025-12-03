# Django E-Commerce with AI Recommendations and Cython Optimization

This project is a Django-based e-commerce web application that features a product recommendation system powered by a machine learning model (TF-IDF) and optimized using Cython for high-performance calculations.

## Features

*   **Django E-Commerce Platform**:
    *   Product listing and details.
    *   User authentication (Login/Logout).
    *   Shopping Cart functionality (Add to cart, View cart).
    *   Checkout process with order creation.
    *   User interaction tracking (Views, Likes, Purchases).

*   **AI Recommendation System**:
    *   **Content-Based Filtering**: Recommends products similar to those a user has liked or purchased.
    *   **TF-IDF Vectorization**: Uses `scikit-learn` to analyze product descriptions and extract features.
    *   **Dynamic User Profiles**: Builds a user profile vector based on the average of their interacted product vectors.

*   **Cython Optimization**:
    *   The core similarity calculation (dot product between user vector and product matrix) is implemented in **Cython** (`shop/utils/recommender.pyx`).
    *   This ensures low latency even as the number of products grows.

## Prerequisites

*   Python 3.8+
*   C Compiler (GCC or Clang) for compiling Cython modules.

## Installation

1.  **Clone the repository** (if applicable) or navigate to the project folder.

2.  **Create and activate a virtual environment**:
    ```bash
    python3 -m venv venv
    source venv/bin/activate  # On Windows use `venv\Scripts\activate`
    ```

3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Compile the Cython extension**:
    This step is crucial for the recommendation engine to work.
    ```bash
    python setup.py build_ext --inplace
    ```

5.  **Apply Database Migrations**:
    ```bash
    python manage.py makemigrations
    python manage.py migrate
    ```

6.  **Populate with Dummy Data**:
    A custom management command is provided to create test users and products.
    ```bash
    python manage.py populate_data
    ```

## Usage

1.  **Run the Development Server**:
    ```bash
    python manage.py runserver
    ```

2.  **Access the Application**:
    Open your web browser and go to `http://127.0.0.1:8000/`.

3.  **Test User Credentials**:
    The `populate_data` command creates a test user:
    *   **Username**: `testuser`
    *   **Password**: `password123`

4.  **Experience Recommendations**:
    *   Log in.
    *   Browse products and click "Like" or "Add to Cart".
    *   Go back to the home page to see the "Recommended for You" section update based on your interactions.

## Project Structure

*   `ecommerce_project/`: Django project settings and main URLs.
*   `shop/`: Main application folder.
    *   `models.py`: Database models (Product, Cart, Order, UserInteraction).
    *   `views.py`: View logic including the recommendation integration.
    *   `utils/recommender.pyx`: **Cython** source file for optimized calculations.
    *   `management/commands/populate_data.py`: Script to generate dummy data.
    *   `templates/`: HTML templates for the UI.
*   `setup.py`: Configuration for building the Cython extension.
*   `requirements.txt`: Python dependencies.

## Technical Details

The recommendation engine works by:
1.  Converting all product descriptions into TF-IDF vectors.
2.  When a user visits, we fetch their "Liked" or "Purchased" products.
3.  We calculate a "User Vector" by averaging the vectors of these products.
4.  We pass this User Vector and the Matrix of all product vectors to the **Cython** function `calculate_scores`.
5.  The Cython function efficiently computes the dot product for every product to find the best matches.
