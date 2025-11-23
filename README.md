# Digital Marketplace

A Django-based digital marketplace with Razorpay payment integration for selling digital products.

## Features

- Product listing and detail pages
- Razorpay payment gateway integration
- Order management system
- Product CRUD operations
- User authentication
- File upload for digital products

## Tech Stack

- **Backend**: Django 5.x
- **Payment**: Razorpay
- **Frontend**: Tailwind CSS
- **Database**: SQLite (development)

## Setup

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd Marketplace
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   ```

3. **Install dependencies**
   ```bash
   pip install django razorpay
   ```

4. **Configure Razorpay**
   
   Create a `.env` file in the project root:
   ```
   RAZORPAY_KEY_ID=your_key_id
   RAZORPAY_KEY_SECRET=your_key_secret
   SECRET_KEY=your_django_secret_key
   DEBUG=True
   ```

5. **Run migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

6. **Create superuser**
   ```bash
   python manage.py createsuperuser
   ```

7. **Run development server**
   ```bash
   python manage.py runserver
   ```

## Project Structure

```
Marketplace/
├── mysite/
│   ├── myapp/
│   │   ├── models.py          # Product, OrderDetail models
│   │   ├── views.py           # View logic
│   │   ├── forms.py           # ProductForm
│   │   ├── templates/
│   │   │   └── myapp/
│   │   │       ├── index.html
│   │   │       ├── detail.html
│   │   │       ├── payment_success.html
│   │   │       └── ...
│   │   └── ...
│   └── mysite/
│       └── settings.py
├── media/                     # Uploaded files
├── .env                       # Environment variables
├── .gitignore
└── README.md
```

## Models

### Product
- name
- description
- price (Float)
- file (FileField)

### OrderDetail
- customer_email
- product (ForeignKey)
- amount (paise)
- razorpay_order_id
- has_paid (Boolean)
- created_on
- updated_on

## Payment Flow

1. User clicks "Buy now" on product detail page
2. JS calls `/api/checkout-session/<id>/` to create Razorpay order
3. Razorpay Checkout modal opens
4. On success → redirects to `/success/?id=<order_id>`
5. On failure → redirects to `/failed/`

## TODO

- [ ] Add payment signature verification
- [ ] Switch to DecimalField for Product.price
- [ ] Add user authentication for orders
- [ ] Implement download link with expiry
- [ ] Add order history page
- [ ] Deploy to production

## License

MIT