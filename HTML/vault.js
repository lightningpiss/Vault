const getCart = () => JSON.parse(localStorage.getItem('cart')) || [];
const saveCart = cart => localStorage.setItem('cart', JSON.stringify(cart));
const getSelected = () => JSON.parse(localStorage.getItem('selectedItems')) || [];
const saveSelected = items => localStorage.setItem('selectedItems', JSON.stringify(items));

function addToCart(name, type, price, image) {
    let cart = getCart();
    let existing = cart.find(i => i.name === name);
    existing ? existing.quantity++ : cart.push({ name, type, price, image, quantity: 1 });
    saveCart(cart);
    updateCart();
    document.querySelectorAll('.addToCart').forEach(btn => {
        if (btn.getAttribute('onclick').includes(name)) {
            btn.textContent = 'Added!';
            setTimeout(() => btn.textContent = 'Add to Cart', 1000);
        }
    });
}

function updateCart() {
    let cart = getCart();
    let badge = document.getElementById('cartCount');
    if (badge) badge.textContent = cart.reduce((s, i) => s + i.quantity, 0);

    let dropdown = document.getElementById('cartDropdown');
    if (!dropdown) return;

    if (cart.length === 0) {
        dropdown.innerHTML = '<li class="cartEmpty" style="padding:16px;color:gray;text-align:center;">Your cart is empty</li>';
        return;
    }

    dropdown.innerHTML = '';
    cart.forEach((item, index) => {
        let li = document.createElement('li');
        li.style.cssText = 'padding:12px 16px;display:flex;align-items:center;gap:12px;border-bottom:1px solid #eee;min-width:260px;';
        li.innerHTML = `
            <input type="checkbox" class="cartCheckbox" data-index="${index}" checked
                style="accent-color:black;width:15px;height:15px;flex-shrink:0;cursor:pointer;">
            <img src="../images/${item.image}" style="width:48px;height:48px;object-fit:cover;border-radius:4px;cursor:pointer;" onclick="goToCheckoutSingle(${index})">
            <div style="flex:1;cursor:pointer;" onclick="goToCheckoutSingle(${index})">
                <p style="font-size:13px;font-weight:bold;color:black;margin:0;">${item.name}</p>
                <p style="font-size:12px;color:gray;margin:0;">₱ ${item.price} × ${item.quantity}</p>
            </div>
            <div style="display:flex;flex-direction:column;align-items:center;gap:4px;">
                <button class="qtyBtn" data-index="${index}" data-delta="1"
                    style="width:22px;height:22px;border:1px solid #ccc;background:white;cursor:pointer;font-size:14px;color:black;line-height:1;">+</button>
                <button class="qtyBtn" data-index="${index}" data-delta="-1"
                    style="width:22px;height:22px;border:1px solid #ccc;background:white;cursor:pointer;font-size:14px;color:black;line-height:1;">−</button>
            </div>`;
        dropdown.appendChild(li);
    });

    dropdown.querySelectorAll('.qtyBtn').forEach(btn => {
        btn.addEventListener('click', function(e) {
            e.stopPropagation();
            changeQty(parseInt(this.dataset.index), parseInt(this.dataset.delta));
        });
    });

    let total = cart.reduce((s, i) => s + i.price * i.quantity, 0);
    let totalLi = document.createElement('li');
    totalLi.style.cssText = 'padding:12px 16px;display:flex;justify-content:space-between;align-items:center;';
    totalLi.innerHTML = `<strong style="color:black;font-size:14px;">Total</strong><strong style="color:black;font-size:14px;">₱ ${total.toLocaleString()}</strong>`;
    dropdown.appendChild(totalLi);

    let checkoutLi = document.createElement('li');
    checkoutLi.style.cssText = 'padding:8px 16px;';
    checkoutLi.innerHTML = `<button onclick="checkoutCart()" style="width:100%;background:black;color:white;border:none;padding:10px;font-size:13px;letter-spacing:2px;cursor:pointer;">CHECKOUT</button>`;
    dropdown.appendChild(checkoutLi);
}

function changeQty(index, delta) {
    let cart = getCart();
    cart[index].quantity += delta;
    if (cart[index].quantity <= 0) cart.splice(index, 1);
    saveCart(cart);
    updateCart();
}

function checkoutCart() {
    let cart = getCart();
    if (!cart.length) return;
    let checkboxes = document.querySelectorAll('.cartCheckbox');
    let selected = [];
    checkboxes.forEach((cb, i) => { if (cb.checked && cart[i]) selected.push({ ...cart[i], cartIndex: i }); });
    if (!selected.length) selected = cart.map((item, i) => ({ ...item, cartIndex: i }));
    saveSelected(selected);
    window.location.href = 'checkout.html';
}

function goToCheckoutSingle(index) {
    let cart = getCart();
    if (!cart[index]) return;
    saveSelected([{ ...cart[index], cartIndex: index }]);
    window.location.href = 'checkout.html';
}

function selectProduct(name, type, price, image) {
    saveSelected([{ name, type, price, image, quantity: 1, cartIndex: null }]);
    window.location.href = 'checkout.html';
}

function loadProduct() {
    let items = getSelected();
    if (!items.length) {
        let single = JSON.parse(localStorage.getItem('selectedProduct'));
        if (single) items = [{ ...single, cartIndex: null }];
    }

    if (!items.length) {
        document.body.innerHTML = `
            <div style="display:flex;flex-direction:column;align-items:center;justify-content:center;height:100vh;gap:16px;background:white;">
                <p style="font-size:13px;letter-spacing:3px;color:gray;">YOUR CART IS EMPTY</p>
                <h2 style="font-size:32px;font-weight:900;letter-spacing:4px;">NOTHING TO CHECKOUT</h2>
                <a href="gotoShop.html" style="background:black;color:white;padding:14px 32px;font-size:13px;letter-spacing:2px;text-decoration:none;">SHOP NOW</a>
            </div>`;
        return;
    }

    let container = document.getElementById('checkoutItems');
    if (container) {
        container.innerHTML = '';
        items.forEach((item, index) => {
            let div = document.createElement('div');
            div.className = 'checkoutItem';
            div.style.cssText = 'display:flex;align-items:center;gap:12px;margin-bottom:12px;';
            div.innerHTML = `
                <img src="../images/${item.image}" style="width:60px;height:60px;object-fit:cover;border-radius:4px;">
                <div style="flex:1;">
                    <p style="margin:0;font-weight:bold;">${item.name}</p>
                    <p style="margin:0;font-size:13px;color:gray;">${item.type}</p>
                    <p style="margin:0;font-size:13px;">₱ ${item.price} × ${item.quantity}</p>
                </div>
                <div style="display:flex;align-items:center;gap:6px;">
                    <button onclick="adjustCheckoutQty(${index},-1)" style="width:24px;height:24px;border:1px solid #ccc;background:white;cursor:pointer;font-size:14px;color:black;">−</button>
                    <span style="font-size:13px;min-width:16px;text-align:center;">${item.quantity}</span>
                    <button onclick="adjustCheckoutQty(${index},1)" style="width:24px;height:24px;border:1px solid #ccc;background:white;cursor:pointer;font-size:14px;color:black;">+</button>
                    <button onclick="removeCheckoutItem(${index})" style="background:none;border:none;font-size:16px;cursor:pointer;color:#999;padding:4px;margin-left:4px;">✕</button>
                </div>`;
            container.appendChild(div);
        });
        let totalEl = document.getElementById('checkoutTotal');
        if (totalEl) totalEl.textContent = '₱ ' + items.reduce((s, i) => s + i.price * i.quantity, 0).toLocaleString();
    }

    let saved = JSON.parse(localStorage.getItem('customerInfo'));
    if (saved) {
        ['customerName','customerAddress','customerContact'].forEach(id => {
            let el = document.getElementById(id);
            if (el) el.value = saved[id.replace('customer','').toLowerCase()] || saved.name || saved.address || saved.contact;
        });
        let pm = document.getElementById('paymentMethod');
        if (pm) { pm.value = saved.payment; toggleGcashField(); }
        let gn = document.getElementById('gcashNumber');
        if (saved.gcash && gn) gn.value = saved.gcash;
    }
}

function adjustCheckoutQty(index, delta) {
    let items = getSelected();
    items[index].quantity += delta;
    if (items[index].quantity <= 0) items.splice(index, 1);
    saveSelected(items);
    loadProduct();
}

function removeCheckoutItem(index) {
    let items = getSelected();
    items.splice(index, 1);
    saveSelected(items);
    loadProduct();
}

function confirmOrder() {
    let name = document.getElementById('customerName').value;
    let address = document.getElementById('customerAddress').value;
    let contact = document.getElementById('customerContact').value;
    let payment = document.getElementById('paymentMethod').value;
    let valid = true;

    document.querySelectorAll('.fieldError').forEach(el => el.textContent = '');
    document.querySelectorAll('.checkoutForm input, .checkoutForm select').forEach(el => el.classList.remove('error'));

    const setError = (errId, inputId, msg) => {
        document.getElementById(errId).textContent = msg;
        document.getElementById(inputId).classList.add('error');
        valid = false;
    };

    if (!name) setError('errorName', 'customerName', 'Full name is required.');
    if (!address) setError('errorAddress', 'customerAddress', 'Address is required.');
    if (!contact) setError('errorContact', 'customerContact', 'Contact number is required.');
    else if (!/^\d{11}$/.test(contact)) setError('errorContact', 'customerContact', 'Please enter a valid 11-digit number.');
    if (!payment) setError('errorPayment', 'paymentMethod', 'Please select a payment method.');

    let gcashEl = document.getElementById('gcashNumber');
    if (payment === 'gcash' && gcashEl) {
        if (!gcashEl.value) setError('errorGcash', 'gcashNumber', 'GCash number is required.');
        else if (!/^\d{11}$/.test(gcashEl.value)) setError('errorGcash', 'gcashNumber', 'Please enter a valid 11-digit GCash number.');
    }

    if (!valid) return;

    let items = getSelected();
    let gcashNum = gcashEl ? gcashEl.value : '';
    let order = { items, customer: { name, address, contact, payment, gcash: gcashNum } };

    localStorage.setItem('currentOrder', JSON.stringify(order));
    localStorage.setItem('customerInfo', JSON.stringify({ name, address, contact, payment, gcash: gcashNum }));

    let cart = getCart();
    items.forEach(ordered => {
        if (ordered.cartIndex != null) {
            let idx = cart.findIndex(c => c.name === ordered.name);
            if (idx !== -1) {
                cart[idx].quantity -= ordered.quantity;
                if (cart[idx].quantity <= 0) cart.splice(idx, 1);
            }
        }
    });
    saveCart(cart);
    localStorage.removeItem('selectedItems');
    localStorage.removeItem('selectedProduct');
    window.location.href = 'confirmation.html';
}

function loadOrder() {
    let order = JSON.parse(localStorage.getItem('currentOrder'));
    if (!order) return;
    let container = document.getElementById('orderItems');
    if (container) {
        container.innerHTML = '';
        order.items.forEach(item => {
            let div = document.createElement('div');
            div.style.cssText = 'display:flex;align-items:center;gap:12px;margin-bottom:14px;';
            div.innerHTML = `
                <img src="../images/${item.image}" style="width:60px;height:60px;object-fit:cover;border-radius:4px;">
                <div>
                    <p style="margin:0;font-weight:bold;">${item.name}</p>
                    <p style="margin:0;font-size:13px;color:gray;">${item.type}</p>
                    <p style="margin:0;font-size:13px;">₱ ${item.price} × ${item.quantity} = ₱ ${(item.price * item.quantity).toLocaleString()}</p>
                </div>`;
            container.appendChild(div);
        });
        let totalEl = document.getElementById('orderTotal');
        if (totalEl) totalEl.textContent = '₱ ' + order.items.reduce((s, i) => s + i.price * i.quantity, 0).toLocaleString();
    }
    const setText = (id, val) => { let el = document.getElementById(id); if (el) el.textContent = val; };
    setText('customerName', order.customer.name);
    setText('customerAddress', order.customer.address);
    setText('customerContact', order.customer.contact);
    setText('paymentMethod', order.customer.payment);
}

let activeCategory = 'all', activeGender = 'all';

function filterCategory(category) {
    if (activeCategory === category) {
        activeCategory = 'all';
        event.target.classList.remove('active');
    } else {
        activeCategory = category;
        document.querySelectorAll('.Categories button').forEach(btn => btn.classList.remove('active'));
        event.target.classList.add('active');
    }
    applyFilters();
}

function filterGender(gender) {
    if (activeGender === gender) {
        activeGender = 'all';
        event.target.classList.remove('active');
    } else {
        activeGender = gender;
        document.querySelectorAll('.genderCat button').forEach(btn => btn.classList.remove('active'));
        event.target.classList.add('active');
    }
    applyFilters();
}

function applyFilters() {
    document.querySelectorAll('.productCard').forEach(card => {
        let cm = activeCategory === 'all' || card.dataset.category === activeCategory;
        let gm = activeGender === 'all' || card.dataset.gender === activeGender;
        card.style.display = (cm && gm) ? 'flex' : 'none';
    });
}

function searchProducts() {
    let query = document.getElementById('exampleFormControlInput1').value.toLowerCase();
    document.querySelectorAll('.productCard').forEach(card => {
        card.style.display = card.querySelector('.productName').textContent.toLowerCase().includes(query) ? 'flex' : 'none';
    });
}

function login() {
    let username = document.getElementById('loginUsername').value;
    let password = document.getElementById('loginPassword').value;
    let user = JSON.parse(localStorage.getItem('user'));
    if (!user) { alert('No account found. Please register first.'); return; }
    if (user.username === username && user.password === password) {
        localStorage.setItem('loggedIn', username);
        updateProfileUI();
    } else {
        alert('Incorrect username or password.');
    }
}

function logout() {
    localStorage.removeItem('loggedIn');
    updateProfileUI();
}

function updateProfileUI() {
    let loggedIn = localStorage.getItem('loggedIn');
    let profileLink = document.querySelector('.Profile a');
    let dropdown = document.querySelector('.Profile .dropdown-menu');
    if (loggedIn) {
        if (profileLink) profileLink.innerHTML = `<i class="fa-solid fa-user"></i> ${loggedIn}`;
        if (dropdown) dropdown.innerHTML = `<li class="Login"><p class="logTitle">Hello, ${loggedIn}!</p><button class="loginBtn" onclick="logout()">Logout</button></li>`;
    } else {
        if (profileLink) profileLink.innerHTML = `<i class="fa-solid fa-user"></i> Profile`;
        if (dropdown) dropdown.innerHTML = `
            <li class="Login">
                <p class="logTitle">Sign in</p>
                <input class="form-control form-control-sm" type="text" id="loginUsername" placeholder="Email">
                <input class="form-control form-control-sm" type="password" id="loginPassword" placeholder="Password">
                <button class="loginBtn" onclick="login()">Login</button>
                <p class="signUp"><a onclick="openModal()">Dont have an account?</a></p>
            </li>`;
    }
}

function registerAndRedirect() {
    let username = document.getElementById('regUsername').value;
    let password = document.getElementById('regPassword').value;
    let confirm = document.getElementById('regConfirm').value;
    if (!username || !password || !confirm) { alert('Please fill in all fields!'); return; }
    if (password !== confirm) { alert('Passwords do not match!'); return; }
    localStorage.setItem('user', JSON.stringify({ username, password }));
    alert('Account created! You can now log in.');
    closeModal();
}

function submitContact() {
    let name = document.getElementById('contactName').value.trim();
    let email = document.getElementById('contactEmail').value.trim();
    let message = document.getElementById('contactMessage').value.trim();
    if (!name || !email || !message) { alert('Please fill in all fields!'); return; }
    document.getElementById('contactName').value = '';
    document.getElementById('contactEmail').value = '';
    document.getElementById('contactMessage').value = '';
    closeContactsModal();
    alert("Message sent! We'll get back to you soon.");
}

function toggleGcashField() {
    let gcashField = document.getElementById('gcashField');
    if (gcashField) gcashField.style.display = document.getElementById('paymentMethod').value === 'gcash' ? 'block' : 'none';
}

const openModal = () => document.getElementById('signUpModal').classList.add('active');
const closeModal = () => document.getElementById('signUpModal').classList.remove('active');
const openTermsModal = () => document.getElementById('termsModal').classList.add('active');
const closeTermsModal = () => document.getElementById('termsModal').classList.remove('active');
const openContactsModal = () => document.getElementById('contactsModal').classList.add('active');
const closeContactsModal = () => document.getElementById('contactsModal').classList.remove('active');
const openPricingModal = () => document.getElementById('pricingModal').classList.add('active');
const closePricingModal = () => document.getElementById('pricingModal').classList.remove('active');

document.addEventListener('click', function(e) {
    ['signUpModal','termsModal','contactsModal','pricingModal'].forEach(id => {
        let modal = document.getElementById(id);
        if (modal && e.target === modal) modal.classList.remove('active');
    });
});

if (window.location.href.includes('checkout')) {
    window.addEventListener('DOMContentLoaded', () => { loadProduct(); updateProfileUI(); });
} else if (window.location.href.includes('confirmation')) {
    window.addEventListener('DOMContentLoaded', () => { loadOrder(); updateProfileUI(); });
} else {
    window.addEventListener('DOMContentLoaded', () => { updateCart(); updateProfileUI(); });
}