
from flask import Flask, render_template_string

app = Flask(__name__)

HTML = r"""
<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">

<title>فروشگاه زیبایی</title>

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
    padding: 30px 15px;
}

header h1 {
    margin: 0 0 10px;
    font-size: 28px;
}

nav {
    background: white;
    padding: 16px 8px;
    text-align: center;
    box-shadow: 0 3px 12px #0001;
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

.product .photo {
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
}

.price {
    color: #a13f6b;
    font-weight: bold;
    font-size: 14px;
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

.add-button {
    width: 100%;
    font-size: 12px;
}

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

.cart-controls button {
    padding: 5px 12px;
}

#total {
    color: #a13f6b;
    font-weight: bold;
}

.clear-button {
    background: #777;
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

    .product .photo {
        height: 230px;
    }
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
    <button onclick="location.href='#products'">
        مشاهده محصولات
    </button>
</section>

<h2 style="text-align:center">محصولات منتخب ما 🌸</h2>

<section class="products" id="products">

    <div class="product" data-name="کرم ویتامین C گاتیو" data-price="2150000">
        <img class="photo" src="/static/vitc.jpg" alt="کرم ویتامین C">
        <h3>کرم ویتامین C گاتیو</h3>
        <p class="price">۲٬۱۵۰٬۰۰۰ تومان</p>
        <button class="add-button">افزودن به سبد خرید 🛒</button>
    </div>

    <div class="product" data-name="تونر روشن‌کننده ویتابلا" data-price="1050000">
        <img class="photo" src="/static/toner.jpg" alt="تونر ویتابلا">
        <h3>تونر روشن‌کننده ویتابلا</h3>
        <p class="price">۱٬۰۵۰٬۰۰۰ تومان</p>
        <button class="add-button">افزودن به سبد خرید 🛒</button>
    </div>

    <div class="product" data-name="مورینگا اکسونیک" data-price="998000">
        <img class="photo" src="/static/moringa.jpg" alt="مورینگا">
        <h3>محصول مورینگا اکسونیک</h3>
        <p class="price">۹۹۸٬۰۰۰ تومان</p>
        <button class="add-button">افزودن به سبد خرید 🛒</button>
    </div>
<!-- محصول ۴ -->
<div class="product" data-name="پنکک لاکچری کوین" data-price="2870000">
    <h3>پنکک لاکچری کوین</h3>
    <p>مرطوب‌کننده، دارای SPF، واترپروف، پوشش بالا، حاوی ویتامین E و کلاژن، بافت سبک.</p>
    <p><del>۲٬۹۹۰٬۰۰۰ تومان</del></p>
    <p class="price">۲٬۸۷۰٬۰۰۰ تومان</p>
    <button class="add-button">افزودن به سبد خرید 🛒</button>
</div>

<!-- محصول ۵ -->
<div class="product" data-name="کرم ضد چروک بیوممتیک" data-price="2300000">
    <h3>کرم ضد چروک بیوممتیک</h3>
    <p>کمک به کاهش چین و چروک، آبرسانی، روشن شدن و افزایش استحکام پوست.</p>
    <p><del>۲٬۴۵۰٬۰۰۰ تومان</del></p>
    <p class="price">۲٬۳۰۰٬۰۰۰ تومان</p>
    <button class="add-button">افزودن به سبد خرید 🛒</button>
</div>

<!-- محصول ۶ -->
<div class="product" data-name="کرم لیفتینگ لاکچری کوین ۱۲۰ میل" data-price="6980000">
    <h3>کرم لیفتینگ ۱۲۰ میل لاکچری کوین</h3>
    <p>آبرسان، کمک به لیفت پوست، کاهش چروک، روشن‌کننده و مناسب خانم‌ها و آقایان.</p>
    <p><del>۷٬۱۵۰٬۰۰۰ تومان</del></p>
    <p class="price">۶٬۹۸۰٬۰۰۰ تومان</p>
    <button class="add-button">افزودن به سبد خرید 🛒</button>
</div>

<!-- محصول ۷ -->
<div class="product" data-name="کرم ضدلک لاکچری کوین" data-price="5380000">
    <h3>کرم ضدلک لاکچری کوین</h3>
    <p>حاوی آلفا آربوتین، نیاسینامید، آلفا بیزابولول و روغن کالاندولا. کمک به روشن شدن و ترمیم پوست.</p>
    <p><del>۵٬۶۰۰٬۰۰۰ تومان</del></p>
    <p class="price">۵٬۳۸۰٬۰۰۰ تومان</p>
    <button class="add-button">افزودن به سبد خرید 🛒</button>
</div>

<!-- محصول ۸ -->
<div class="product" data-name="کرم ضد آفتاب ۸ ساعته لاکچری کوین" data-price="5330000">
    <h3>کرم ضدآفتاب ۸ ساعته لاکچری کوین</h3>
    <p>حجم ۵۰ میل، SPF 50، فاقد چربی، حاوی هیالورونیک اسید و ویتامین A و E، بافت سبک.</p>
    <p><del>۵٬۴۹۰٬۰۰۰ تومان</del></p>
    <p class="price">۵٬۳۳۰٬۰۰۰ تومان</p>
    <button class="add-button">افزودن به سبد خرید 🛒</button>
</div>

<!-- محصول ۹ -->
<div class="product" data-name="کرم پودر لاکچری کوین به همراه پد" data-price="5585000">
    <h3>کرم پودر لاکچری کوین به همراه پد</h3>
    <p>پوشانندگی بالا، ضدآب، مات و مخملی، بدون ماسیدن و کیکی شدن روی پوست.</p>
    <p><del>۵٬۶۹۰٬۰۰۰ تومان</del></p>
    <p class="price">۵٬۵۸۵٬۰۰۰ تومان</p>
    <button class="add-button">افزودن به سبد خرید 🛒</button>
</div>

<!-- محصول ۱۰ -->
<div class="product" data-name="محلول روغن تقویت مژه لاکچری کوین" data-price="3390000">
    <h3>محلول روغن تقویت مژه لاکچری کوین</h3>
    <p>حجم ۴ میل، کمک به تقویت، افزایش استحکام و ضخامت مژه‌ها.</p>
    <p><del>۳٬۷۰۰٬۰۰۰ تومان</del></p>
    <p class="price">۳٬۳۹۰٬۰۰۰ تومان</p>
    <button class="add-button">افزودن به سبد خرید 🛒</button>
</div>

<!-- محصول ۱۱ -->
<div class="product" data-name="رژ لب مایع لاکچری کوین ۱۲۶" data-price="1510000">
    <h3>رژ لب مایع لاکچری کوین ۱۲۶</h3>
    <p>طعم‌دار، حجم‌دهنده، ضدآب، رنگ ثابت، پوشش بالا و خشک شدن کمتر از ۳۰ ثانیه.</p>
    <p><del>۱٬۶۳۰٬۰۰۰ تومان</del></p>
    <p class="price">۱٬۵۱۰٬۰۰۰ تومان</p>
    <button class="add-button">افزودن به سبد خرید 🛒</button>
</div>

<!-- محصول ۱۲ -->
<div class="product" data-name="رژ لب مایع لاکچری کوین" data-price="2995000">
    <h3>رژ لب مایع لاکچری کوین</h3>
    <p>سوپر مات، بدون چسبندگی، رنگ ثابت، ضدآب و بدون پوسته شدن.</p>
    <p><del>۳٬۲۵۰٬۰۰۰ تومان</del></p>
    <p class="price">۲٬۹۹۵٬۰۰۰ تومان</p>
    <button class="add-button">افزودن به سبد خرید 🛒</button>
</div>

<!-- محصول ۱۳ -->
<div class="product" data-name="کرم ضد جوش بیوممتیک" data-price="1980000">
    <h3>کرم ضد جوش بیوممتیک</h3>
    <p>مناسب پوست چرب و مستعد آکنه، آبرسان، جذب سریع و حاوی عصاره قارچ فومس.</p>
    <p><del>۲٬۲۵۰٬۰۰۰ تومان</del></p>
    <p class="price">۱٬۹۸۰٬۰۰۰ تومان</p>
    <button class="add-button">افزودن به سبد خرید 🛒</button>
</div>
</section>

<section id="cart">
    <h2>🛒 سبد خرید من</h2>
    <div id="cartItems">هنوز محصولی انتخاب نکرده‌اید.</div>
    <hr>
    <h3>مبلغ کل: <span id="total">۰</span> تومان</h3>
    <button class="clear-button" onclick="clearCart()">
        خالی کردن سبد خرید
    </button>
</section>

<footer id="contact">
    <h3>ارتباط با فروشگاه</h3>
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
            cart.push({
                name: name,
                price: price,
                quantity: 1
            });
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

    document.getElementById('total').innerText =
        formatPrice(total);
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
</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
