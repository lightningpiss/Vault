function selectProduct(name, type, price, image) {
    let product = { name, type, price, image };
    localStorage.setItem('selectedProduct', JSON.stringify(product));
    window.location.href = 'checkout.html';
}

function loadProduct() {
    let product = JSON.parse(localStorage.getItem('selectedProduct'));
    if (!product) return;
    document.getElementById('productName').textContent = product.name;
    document.getElementById('productType').textContent = product.type;
    document.getElementById('productPrice').textContent = '₱ ' + product.price;
    document.getElementById('productImage').src = '../images/' + product.image;
}

function confirmOrder() {
    let name = document.getElementById('customerName').value;
    let address = document.getElementById('customerAddress').value;
    let contact = document.getElementById('customerContact').value;
    let payment = document.getElementById('paymentMethod').value;

    if (!name || !address || !contact || !payment) {
        alert('Please fill in all fields!');
        return;
    }

    let order = {
        product: JSON.parse(localStorage.getItem('selectedProduct')),
        customer: { name, address, contact, payment }
    };

    localStorage.setItem('currentOrder', JSON.stringify(order));

    // Only subtract from cart if coming from cart checkout
    let checkoutIndex = localStorage.getItem('checkoutIndex');
    if (checkoutIndex !== null) {
        let cart = getCart();
        let index = parseInt(checkoutIndex);
        cart[index].quantity -= 1;
        if (cart[index].quantity <= 0) {
            cart.splice(index, 1);
        }
        saveCart(cart);
    }

    localStorage.removeItem('selectedProduct');
    localStorage.removeItem('checkoutIndex');

    window.location.href = 'confirmation.html';
}
function loadOrder() {
    let order = JSON.parse(localStorage.getItem('currentOrder'));
    if (!order) return;
    document.getElementById('productImage').src = '../images/' + order.product.image;
    document.getElementById('productName').textContent = order.product.name;
    document.getElementById('productType').textContent = order.product.type;
    document.getElementById('productPrice').textContent = '₱ ' + order.product.price;
    document.getElementById('customerName').textContent = order.customer.name;
    document.getElementById('customerAddress').textContent = order.customer.address;
    document.getElementById('customerContact').textContent = order.customer.contact;
    document.getElementById('paymentMethod').textContent = order.customer.payment;
}

function getCart() {
    return JSON.parse(localStorage.getItem('cart')) || [];
}

function saveCart(cart) {
    localStorage.setItem('cart', JSON.stringify(cart));
}

function addToCart(name, type, price, image) {
    let cart = getCart();

    let existing = cart.find(item => item.name === name);
    if (existing) {
        existing.quantity += 1;
    } else {
        cart.push({ name, type, price, image, quantity: 1 });
    }

    saveCart(cart);
    updateCart();

    let buttons = document.querySelectorAll('.addToCart');
    buttons.forEach(btn => {
        if (btn.getAttribute('onclick').includes(name)) {
            btn.textContent = 'Added!';
            setTimeout(() => btn.textContent = 'Add to Cart', 1000);
        }
    });
}

function updateCart() {
    let cart = getCart();

    let totalItems = cart.reduce((sum, item) => sum + item.quantity, 0);
    let badge = document.getElementById('cartCount');
    if (badge) badge.textContent = totalItems;

    let dropdown = document.getElementById('cartDropdown');
    if (!dropdown) return;

    dropdown.innerHTML = '';

    if (cart.length === 0) {
        dropdown.innerHTML = '<li class="cartEmpty" style="padding:16px;color:gray;text-align:center;">Your cart is empty</li>';
        return;
    }

    cart.forEach((item, index) => {
    let li = document.createElement('li');
    li.style.cssText = 'padding:12px 16px;display:flex;align-items:center;gap:12px;border-bottom:1px solid #eee;min-width:260px;cursor:pointer;';
    li.onclick = function() {
        localStorage.setItem('selectedProduct', JSON.stringify(item));
        localStorage.setItem('checkoutIndex', index.toString());
        window.location.href = 'checkout.html';
    };
    li.innerHTML = `
        <img src="../images/${item.image}" style="width:48px;height:48px;object-fit:cover;border-radius:4px;">
        <div style="flex:1;">
            <p style="font-size:13px;font-weight:bold;color:black;margin:0;">${item.name}</p>
            <p style="font-size:12px;color:gray;margin:0;">₱ ${item.price} × ${item.quantity}</p>
        </div>
        <div style="display:flex;flex-direction:column;align-items:center;gap:4px;">
            <button class="qtyBtn" data-index="${index}" data-delta="1" style="width:22px;height:22px;border:1px solid #ccc;background:white;cursor:pointer;font-size:14px;color:black;line-height:1;">+</button>
            <button class="qtyBtn" data-index="${index}" data-delta="-1" style="width:22px;height:22px;border:1px solid #ccc;background:white;cursor:pointer;font-size:14px;color:black;line-height:1;">−</button>
        </div>
    `;
    dropdown.appendChild(li);
});

    dropdown.querySelectorAll('.qtyBtn').forEach(btn => {
        btn.addEventListener('click', function(e) {
            e.stopPropagation();
            changeQty(parseInt(this.dataset.index), parseInt(this.dataset.delta));
        });
    });

    let total = cart.reduce((sum, item) => sum + item.price * item.quantity, 0);
    let totalLi = document.createElement('li');
    totalLi.style.cssText = 'padding:12px 16px;display:flex;justify-content:space-between;align-items:center;';
    totalLi.innerHTML = `
        <strong style="color:black;font-size:14px;">Total</strong>
        <strong style="color:black;font-size:14px;">₱ ${total.toLocaleString()}</strong>
    `;
    dropdown.appendChild(totalLi);

    let checkoutLi = document.createElement('li');
    checkoutLi.style.cssText = 'padding:8px 16px;';
    checkoutLi.innerHTML = `<button onclick="checkoutCart()" style="width:100%;background:black;color:white;border:none;padding:10px;font-size:13px;letter-spacing:2px;cursor:pointer;">CHECKOUT</button>`;
    dropdown.appendChild(checkoutLi);
}

function changeQty(index, delta) {
    let cart = getCart();
    cart[index].quantity += delta;
    if (cart[index].quantity <= 0) {
        cart.splice(index, 1);
    }
    saveCart(cart);
    updateCart();
}

function checkoutCart() {
    let cart = getCart();
    if (cart.length === 0) return;
    localStorage.setItem('selectedProduct', JSON.stringify(cart[0]));
    localStorage.setItem('checkoutIndex', '0');
    window.location.href = 'checkout.html';
}

if (window.location.href.includes('checkout')) {
    window.addEventListener('DOMContentLoaded', loadProduct);
} else if (window.location.href.includes('confirmation')) {
    window.addEventListener('DOMContentLoaded', loadOrder);
} else {
    let cart = JSON.parse(localStorage.getItem('cart')) || [];
    let total = cart.reduce((sum, item) => sum + item.quantity, 0);
    
    window.addEventListener('DOMContentLoaded', function() {
        updateCart();
        let badge = document.getElementById('cartCount');
        if (badge) badge.textContent = total;
    });
}
let activeCategory = 'all';
let activeGender = 'all';

function filterCategory(category) {
    activeCategory = category;
    applyFilters();

    let buttons = document.querySelectorAll('.Categories button');
    buttons.forEach(btn => btn.classList.remove('active'));
    event.target.classList.add('active');
}

function filterGender(gender) {
    activeGender = gender;
    applyFilters();

    let buttons = document.querySelectorAll('.genderCat button');
    buttons.forEach(btn => btn.classList.remove('active'));
    event.target.classList.add('active');
}

function applyFilters() {
    let cards = document.querySelectorAll('.productCard');
    cards.forEach(card => {
        let categoryMatch = activeCategory === 'all' || card.dataset.category === activeCategory;
        let genderMatch = activeGender === 'all' || card.dataset.gender === activeGender;
        card.style.display = (categoryMatch && genderMatch) ? 'flex' : 'none';
    });
}
function searchProducts() {
    let query = document.getElementById('exampleFormControlInput1').value.toLowerCase();
    let cards = document.querySelectorAll('.productCard');
    
    cards.forEach(card => {
        let name = card.querySelector('.productName').textContent.toLowerCase();
        if (name.includes(query)) {
            card.style.display = 'flex';
        } else {
            card.style.display = 'none';
        }
    });
}