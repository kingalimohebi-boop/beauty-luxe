
from flask import Flask, render_template_string

app = Flask(__name__)

WHATSAPP_NUMBER = "989365770872"

products = [
    {"name": "کرم ویتامین C گاتیو", "price": 2150000, "image": "vitc.jpg", "description": "مراقبت و شادابی پوست"},
    {"name": "تونر روشن‌کننده ویتابلا", "price": 1050000, "image": "toner.jpg", "description": "تونر مراقبت و روشن‌کننده پوست"},
    {"name": "محصول مورینگا اکسونیک", "price": 998000, "image": "moringa.jpg", "description": "محصول مراقبت از پوست"},
    {"name": "پنکک لاکچری کوین", "price": 2870000, "old_price": 2990000, "image": "فایل_0000000081048210b7866b9bd62102b7.png", "description": "پوشش بالا، سبک، حاوی ویتامین E و کلاژن"},
    {"name": "کرم ضد چروک بیوممتیک", "price": 2300000, "old_price": 2450000, "image": "فایل_0000000026bc8210af2c261f07b95b92.png", "description": "کمک به کاهش خطوط و چین‌وچروک"},
    {"name": "کرم لیفتینگ ۱۲۰ میل لاکچری کوین", "price": 6980000, "old_price": 7150000, "image": "IMG_20261215_180819_899.jpg", "description": "کمک به آبرسانی و لیفت پوست"},
    {"name": "کرم ضدلک لاکچری کوین", "price": 5380000, "old_price": 5600000, "image": "9fdd92984b131c3a17699cc106703e45.jpg", "description": "حاوی آلفا آربوتین و نیاسینامید"},
    {"name": "کرم ضدآفتاب ۸ ساعته لاکچری کوین", "price": 5330000, "old_price": 5490000, "image": "5bfbbcca246d15cc79d62210c2079efd.jpg", "description": "SPF50، حجم ۵۰ میل، فاقد چربی"},
    {"name": "کرم پودر لاکچری کوین به همراه پد", "price": 5585000, "old_price": 5690000, "image": "ffedb5d1396c85f44c9bdff96316ab79.jpg", "description": "پوشانندگی بالا با جلوه مات و مخملی"},
    {"name": "روغن تقویت مژه لاکچری کوین", "price": 3390000, "old_price": 3700000, "image": "IMG_20261222_233429_008.jpg", "description": "حجم ۴ میل، کمک به تقویت مژه"},
    {"name": "رژ لب مایع لاکچری کوین", "price": 2995000, "old_price": 3250000, "image": "تصویر_۲۰۲۶۱۲۲۲_۲۳۴۳۲۳_BIZMLM.jpg", "description": "سوپر مات و ماندگاری بالا"},
    {"name": "رژ لب مایع لاکچری کوین ۱۲۶", "price": 1510000, "old_price": 1630000, "image": "تصویر_۲۰۲۶۱۲۲۲_۲۳۴۳۳۲_BIZMLM.jpg", "description": "رنگ ثابت، پوشش بالا و ضدآب"},
    {"name": "کرم ضد جوش بیوممتیک", "price": 1980000, "old_price": 2250000, "image": "IMG_20261215_181820_713.jpg", "description": "مناسب پوست چرب و مستعد جوش"}
]

HTML = r"""
<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>BEAUTY LUXE | فروشگاه زیبایی</title>
<style>
* { box-sizing: border-box; }
body {
    margin: 0;
    font-family: Tahoma, sans-serif;
    background: #fff7fa;
    color: #35202b;
}
header {
    background: linear-gradient(135deg,#351326,#a64f78);
    color: white;
    text-align: center;
    padding: 32px 15px;
}
header h1 { margin: 0 0 10px; font-size: 30px; }
nav {
    background: white;
    padding: 16px 8px;
    text-align: center;
    box-shadow: 0 3px 12px #0001;
    position: sticky;
    top: 0;
    z-index: 10;
}
nav a {
    color: #873c61;
    text-decoration: none;
    margin: 0 10px;
    font-size: 14px;
}
.hero {
    margin: 20px;
    padding: 35px 15px;
    border-radius: 20px;
    background: linear-gradient(135deg,#f6d6e3,#fff0e7);
    text-align: center;
}
.hero h2 { color: #752d50; }
.hero p { line-height: 2; }
.products {
    display: grid;
    grid-template-columns: repeat(2,minmax(0,1fr));
    gap: 14px;
    padding: 15px;
}
.product {
    background: white;
    border-radius: 16px;
    padding: 10px;
    text-align: center;
    box-shadow: 0 4px 18px #6d294c15;
    min-width: 0;
}
.photo {
    width: 100%;
    height: 155px;
    object-fit: contain;
    background: #fff5f8;
    border-radius: 12px;
    display: block;
}
.product h3 {
    font-size: 14px;
    min-height: 38px;
    line-height: 1.8;
}
.description {
    font-size: 11px;
    color: #806477;
    line-height: 1.8;
    min-height: 38px;
}
.price {
    color: #a13f6b;
    font-weight: bold;
    font-size: 14px;
}
.old-price {
    color: #999;
    font-size: 11px;
    text-decoration: line-through;
}
button {
    background: #873c61;
    color: white;
    border: 0;
    padding: 11px 10px;
    border-radius: 10px;
    cursor: pointer;
    font-family: inherit;
}
.add-button { width: 100%; font-size: 12px; }
#cart {
    background: white;
    margin: 20px 15px;
    padding: 20px;
    border-radius: 18px;
    box-shadow: 0 4px 18px #6d294c15;
}
.cart-item {
    border-bottom: 1px solid #f0dce5;
    padding: 12px 0;
}
.cart-controls {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-top: 10px;
}
.cart-controls button { padding: 5px 12px; }
#total { color: #a13f6b; font-weight: bold; }
.clear-button { background: #777; }
.order-form {
    margin-top: 20px;
    padding-top: 15px;
    border-top: 1px solid #f0dce5;
}
.order-form input {
    width: 100%;
    padding: 14px;
    margin: 7px 0;
    border: 1px solid #e3cbd7;
    border-radius: 10px;
    font-family: Tahoma;
    font-size: 14px;
}
.whatsapp-button {
    width: 100%;
    background: #168b45;
    font-size: 15px;
    padding: 15px;
    margin-top: 10px;
}
footer {
    text-align: center;
    padding: 25px;
    color: #80536a;
}
@media (min-width: 700px) {
    .products {
        grid-template-columns: repeat(3,minmax(0,1fr));
        padding: 25px;
        gap: 20px;
    }
    .photo { height: 230px; }
}
</style>
</head>
<body>

<header>
    <h1>BEAUTY LUXE ✨</h1>
    <p>فروشگاه تخصصی زیبایی و مراقبت پوست</p>
</header>

<nav>
    <a href="#products">محصولات</a>
    <a href="#cart">سبد خرید 🛒</a>
    <a href="#contact">ارتباط با ما</a>
</nav>

<section class="hero">
    <h2>زیبایی خودت را کشف کن ✨</h2>
    <p>مجموعه‌ای از محصولات آرایشی و مراقبتی با کیفیت</p>
    <button onclick="location.href='#products'">مشاهده محصولات</button>
</section>

<h2 style="text-align:center">محصولات منتخب ما 🌸</h2>

<section class="products" id="products">
{% for p in products %}
<div class="product"
     data-name="{{ p.name }}"
     data-price="{{ p.price }}">
    <img class="photo"
         src="{{ url_for('static', filename=p.image) }}"
         alt="{{ p.name }}">
    <h3>{{ p.name }}</h3>
    <p class="description">{{ p.description }}</p>
    {% if p.old_price %}
    <p class="old-price">{{ "{:,}".format(p.old_price) }} تومان</p>
    {% endif %}
    <p class="price">{{ "{:,}".format(p.price) }} تومان</p>
    <button class="add-button">افزودن به سبد خرید 🛒</button>
</div>
{% endfor %}
</section>

<section id="cart">
    <h2>🛒 سبد خرید من</h2>
    <div id="cartItems">هنوز محصولی انتخاب نکرده‌اید.</div>
    <hr>
    <h3>مبلغ کل: <span id="total">۰</span> تومان</h3>

    <div class="order-form">
        <h3>📝 اطلاعات ثبت سفارش</h3>
        <p style="font-size:12px;color:#806477">
            برای ارسال سفارش به واتساپ، نام و شماره موبایل خود را وارد کنید.
        </p>
        <input type="text" id="customerName"
               placeholder="نام و نام خانوادگی">
        <input type="tel" id="customerPhone"
               placeholder="شماره موبایل، مثال: 09123456789"
               inputmode="tel">
        <button class="whatsapp-button" onclick="sendOrderToWhatsApp()">
            ثبت سفارش و ارسال به واتساپ
        </button>
    </div>

    <button class="clear-button" onclick="clearCart()"
            style="margin-top:12px">
        خالی کردن سبد خرید
    </button>
</section>

<footer id="contact">
    <h3>BEAUTY LUXE</h3>
    <p>برای سفارش و مشاوره با ما در ارتباط باشید ❤️</p>
</footer>

<script>
let cart = [];

document.querySelectorAll('.add-button').forEach(button => {
    button.addEventListener('click', function() {
        const product = this.closest('.product');
        const name = product.dataset.name;
        const price = Number(product.dataset.price);

        let item = cart.find(p => p.name === name);
        if (item) {
            item.quantity++;
        } else {
            cart.push({name, price, quantity: 1});
        }
        showCart();
    });
});

function formatPrice(number) {
    return number.toLocaleString('fa-IR');
}

function showCart() {
    const container = document.getElementById('cartItems');
    let total = 0;

    if (cart.length === 0) {
        container.innerHTML = 'هنوز محصولی انتخاب نکرده‌اید.';
        document.getElementById('total').innerText = '۰';
        return;
    }

    container.innerHTML = '';

    cart.forEach((item, index) => {
        total += item.price * item.quantity;

        const div = document.createElement('div');
        div.className = 'cart-item';

        const name = document.createElement('strong');
        name.textContent = item.name;

        const price = document.createElement('p');
        price.textContent = formatPrice(item.price) + ' تومان';

        const controls = document.createElement('div');
        controls.className = 'cart-controls';

        const minus = document.createElement('button');
        minus.textContent = '−';
        minus.onclick = () => changeQuantity(index, -1);

        const count = document.createElement('span');
        count.textContent = formatPrice(item.quantity);

        const plus = document.createElement('button');
        plus.textContent = '+';
        plus.onclick = () => changeQuantity(index, 1);

        controls.append(minus, count, plus);
        div.append(name, price, controls);
        container.appendChild(div);
    });

    document.getElementById('total').innerText = formatPrice(total);
}

function changeQuantity(index, amount) {
    cart[index].quantity += amount;
    if (cart[index].quantity <= 0) {
        cart.splice(index, 1);
    }
    showCart();
}

function clearCart() {
    cart = [];
    showCart();
}

function sendOrderToWhatsApp() {
    if (cart.length === 0) {
        alert('سبد خرید شما خالی است. ابتدا محصول انتخاب کنید.');
        return;
    }

    const name = document.getElementById('customerName').value.trim();
    const phone = document.getElementById('customerPhone').value.trim();

    if (name.length < 3) {
        alert('لطفاً نام و نام خانوادگی خود را وارد کنید.');
        return;
    }

    const normalizedPhone = phone.replace(/[\s-]/g, '');
    if (!/^(09\d{9}|\+989\d{9}|00989\d{9})$/.test(normalizedPhone)) {
        alert('لطفاً شماره موبایل معتبر وارد کنید.');
        return;
    }

    let total = 0;
    let message = 'سلام، می‌خواهم از فروشگاه BEAUTY LUXE سفارش ثبت کنم 🌸\n\n';
    message += 'نام مشتری: ' + name + '\n';
    message += 'شماره تماس: ' + phone + '\n\n';
    message += '🛍 محصولات سفارش:\n';

    cart.forEach((item, index) => {
        const subtotal = item.price * item.quantity;
        total += subtotal;
        message += (index + 1) + '. ' + item.name +
                   ' × ' + item.quantity +
                   ' = ' + formatPrice(subtotal) + ' تومان\n';
    });

    message += '\n💰 مبلغ کل: ' + formatPrice(total) + ' تومان\n';
    message += '\nلطفاً روش پرداخت و ادامه ثبت سفارش را اعلام کنید.';

    const url = 'https://wa.me/""" + "{{ whatsapp_number }}" + r"""?text='
                + encodeURIComponent(message);

    window.open(url, '_blank');
}
</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(
        HTML,
        products=products,
        whatsapp_number=WHATSAPP_NUMBER
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
