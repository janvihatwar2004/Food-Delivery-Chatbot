document.addEventListener("DOMContentLoaded", function () {
    // ✨ SEARCH FUNCTIONALITY WITH FOOD MENU
    const searchBar = document.getElementById("searchBar");
    const resultsDiv = document.getElementById("searchResults");

    const foodMenu = {
          // Beverages
        "Coffee☕": "Beverages.html", "Strawberry Milkshake🍓🥤": "Beverages.html", "Mango Juice🥭🍹": "Beverages.html", 
        "Lassi🥛🥛": "Beverages.html", "Mountain Dew🥶🥤": "Beverages.html", "Tea ☕": "Beverages.html", 
        "Pepsi🥤": "Beverages.html", "Mojito 🍹": "Beverages.html", "Beer 🍺": "Beverages.html",

        // Desserts
        "Ice Cream 🍰": "Desserts.html", "Choco Lava Cake 🥞": "Desserts.html", "Cake 🎂": "Desserts.html",
        "Pastry 🍰": "Desserts.html", "Cookies 🍪": "Desserts.html", "Brownie 🍫": "Desserts.html", 
        "Matka Kulfi 🍦🥥": "Desserts.html", "Waffle 🧇": "Desserts.html",

        // Soup
        "Tomato Soup 🍅🥣": "soup.html", "Sweet Corn Soup 🌽": "soup.html", "Hot & Sour Soup 🌶️🍜": "soup.html",
        "Manchow Soup 🍜🥬": "soup.html", "Minestrone Soup 🥕🍅": "soup.html", "Mushroom Soup 🍄🥣": "soup.html",
        "Chicken Soup 🍗🍜": "soup.html", "Mutton Soup 🥩🍜": "soup.html", "Vegetable Soup 🥦🥕": "soup.html",
        "Lentil Soup (Dal Soup) 🫘🍲": "soup.html",

        // South Indian
        "Masala Dosa🌯": "South-Indian.html", "Idli 🍚": "South-Indian.html", "Uttapam 🥞": "South-Indian.html",
        "Sambar Vada🍩": "South-Indian.html", "Upma 🍲": "South-Indian.html", "Payasam 🍯": "South-Indian.html",
        "Appe 🍘": "South-Indian.html", "Sabudana Khicdi🍚": "South-Indian.html",

        // Italian Cuisine
        "Pizza 🍕": "Italian-Cuisine.html", "Pasta 🍝": "Italian-Cuisine.html", "Italian Salad🥗": "Italian-Cuisine.html",

        // Fast Food
        "Burger🍔": "Fast-Food.html", "Sandwich🥪": "Fast-Food.html", "French Fries🍟": "Fast-Food.html",
        "Popcorn🍿": "Fast-Food.html", "Panipuri🥙": "Fast-Food.html", "Pav Bhaji 🍛": "Fast-Food.html",
        "Vada Pav 🍔": "Fast-Food.html", "Samosa 🥟": "Fast-Food.html", "Chole Bhatura 🍽️": "Fast-Food.html",
        "Bhel 🥗🌶️": "Fast-Food.html", "Misal Pav 🍛🍞": "Fast-Food.html", "Dhokla 🍮": "Fast-Food.html",
        "Sambar Vadi 🥟": "Fast-Food.html", "Kachori 🥙": "Fast-Food.html",

        // Chinese
        "Manchurian 🍲": "Chinese.html", "Noodles 🍜": "Chinese.html", "Momos🥟": "Chinese.html", "Sushi🍣": "Chinese.html",

        // Sweets
        "Rasmalai 🍥": "Sweets.html", "Kaju Katli 🍘": "Sweets.html", "Ladoo 🍮": "Sweets.html", 
        "Jalebi 🌀🍯": "Sweets.html", "Peda 🍪": "Sweets.html", "Rasgulla 🍡": "Sweets.html", 
        "Shrikhand 🍨": "Sweets.html", "Gulab Jamun 🍩": "Sweets.html", "Gajar Halwa 🥕🍛": "Sweets.html", 
        "Puranpoli 🍪": "Sweets.html",

        // Curry
        "Mutter Paneer 🧀🍛": "Curry.html", "Egg Curry 🥚🍛": "Curry.html", "Shahi Paneer 🍛🧀": "Curry.html", 
        "Aloo Chole 🥔🍛": "Curry.html", "Rajma Curry 🫘🍛": "Curry.html", "Thai Curry 🍜🥥": "Curry.html", 
        "Butter Chicken 🍗🍛": "Curry.html", "Fish Curry 🐟🍛": "Curry.html",

        // Rice
        "Fried Rice 🍚🔥": "rice.html", "Veg Biryani 🥦🍛": "rice.html", "Non-Veg Biryani 🍗🍛": "rice.html", 
        "Plain Rice 🍚": "rice.html", "Jeera Rice 🌿🍚": "rice.html", "Garlic Rice 🧄🍚": "rice.html", 
        "Tawa Pulav 🍛🍲": "rice.html", "Veg Pulav 🥕🌽": "rice.html", "Curd Rice 🍚🥛": "rice.html", 
        "Lemon Rice 🍋🍚": "rice.html",

        // Thali
        "Maharashtrian Thali🍛": "thali.html", "South Indian Thali🌿🍛": "thali.html", "Non-Veg Thali🍗": "thali.html", 
        "Gujarati Thali🥗🍚": "thali.html", "Rajasthani Thali 🏜️🍞": "thali.html", "Bengali Thali🐟🍚": "thali.html", 
        "Jain Thali🍛🥗": "thali.html",

        // Roti
        "Garlic Naan 🧄🫓": "roti.html", "Butter Naan 🧈🫓": "roti.html", "Plain Roti 🍞": "roti.html", 
        "Tawa Roti 🍞🔥": "roti.html", "Tandoori Roti 🔥🫓": "roti.html", "Rumali Roti 🥙": "roti.html", 
        "Makki ki Roti 🌽🫓": "roti.html",

        // Paratha
        "Aloo Paratha🥔": "paratha.html", "Methi Paratha 🌿": "paratha.html", "Palak Paratha 🥦": "paratha.html",
        "Paneer Paratha 🧀": "paratha.html", "Gujarati Thepla 🌾": "paratha.html",
		
       // Veggies
        "Methi Aloo 🌿": "Veggies.html", "Gobi Aloo🥦": "Veggies.html", "Mushroom 🍄": "Veggies.html", 
        "Sarson da Saag 🌿": "Veggies.html", "Veg Kolhapuri 🌶️": "Veggies.html", "Sev Tamatar 🍅": "Veggies.html", 
        "Mix Veg 🥦🥕": "Veggies.html", "Paneer Bhurji 🧀🍳": "Veggies.html",
		
        // Chutney
        "Aam Achaar🥭": "Chutneys.html", "Imli Chutney 🌰": "Chutneys.html", "Schezwan Chutney 🌶️": "Chutneys.html", 
        "Tamatar Sauce 🍅🥫": "Chutneys.html", "Jam 🍓🍯": "Chutneys.html", "Lemon Pickle 🍋": "Chutneys.html", 
        "Mix Pickle 🥭🍋": "Chutneys.html", "Mirchi Pickle 🌶️🥄": "Chutneys.html"

    };

    searchBar.addEventListener("keyup", function () {
        let filter = searchBar.value.toLowerCase().trim();
        resultsDiv.innerHTML = "";
        resultsDiv.style.display = filter ? "block" : "none";

        let foundResults = false;
        Object.keys(foodMenu).forEach(item => {
            if (item.toLowerCase().includes(filter)) {
                let resultItem = document.createElement("div");
                resultItem.classList.add("search-item");
                resultItem.innerHTML = `<a href="${foodMenu[item]}">${item}</a>`;
                resultsDiv.appendChild(resultItem);
                foundResults = true;
            }
        });
        if (!foundResults) resultsDiv.style.display = "none";
    });

    document.addEventListener("click", function (event) {
        if (!searchBar.contains(event.target) && !resultsDiv.contains(event.target)) {
            resultsDiv.style.display = "none";
        }
    });

    // ✨ AUTO-SCROLL WITH SMOOTH ANIMATION FOR OFFER CARDS
    const offerContainer = document.getElementById('offers-container');
    if (offerContainer) {
        const offerCards = document.querySelectorAll('.offer-card');
        let currentOfferIndex = 0;

        // Apply CSS transition
        offerCards.forEach(card => {
            card.style.transition = "transform 1s ease-in-out";
        });

        function autoScrollOffers() {
            currentOfferIndex = (currentOfferIndex + 1) % offerCards.length;

            offerCards.forEach((card, index) => {
                card.style.transform = index === currentOfferIndex ? "scale(1.1)" : "scale(1)";
            });

            offerContainer.scrollLeft = currentOfferIndex * (offerCards[0].offsetWidth + 20);
        }
        setInterval(autoScrollOffers, 2000);
    }

    // ✨ FEEDBACK FORM SUCCESS MESSAGE
    const feedbackForm = document.getElementById('feedback-form');
    if (feedbackForm) {
        feedbackForm.addEventListener('submit', function (event) {
            event.preventDefault();
            document.getElementById('success-message').style.display = 'block';
            feedbackForm.reset();
        });
    }

    // ✨ FOOD CATEGORIES DOT SCROLLBAR
    const foodScroll = document.getElementById("foodScroll");
    const dotsContainer = document.getElementById("dotsContainer");
    if (foodScroll && dotsContainer) {
        const foodItems = document.querySelectorAll(".food-item");
        let totalItems = foodItems.length;

        for (let i = 0; i < totalItems; i++) {
            let dot = document.createElement("span");
            dot.classList.add("dot");
            if (i === 0) dot.classList.add("active");
            dotsContainer.appendChild(dot);
        }

        const dots = document.querySelectorAll(".dot");
        function updateDots() {
            let scrollLeft = foodScroll.scrollLeft;
            let itemWidth = foodItems[0].offsetWidth + 20;
            let index = Math.round(scrollLeft / itemWidth);
            dots.forEach((dot, i) => dot.classList.toggle("active", i === index));
        }
        foodScroll.addEventListener("scroll", updateDots);
    }
});